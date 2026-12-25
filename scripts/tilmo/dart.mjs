// Tilmo miyasini ilovaga ko'chiradi: src/lib/tilmo/{words,grammar,explain,brain}.ts → Dart (bitta manba, ikki dastur).
//   node scripts/tilmo/dart.mjs [ilova papkasi]      (standart: ../lingrow_flutter)
// Yozadi: lib/data/tilmo/miya.g.dart va assets/data/tilmo/*.json. JS amallari lib/data/tilmo/js.dart da.
// Keyin: dart format + flutter test test/tilmo_miya_test.dart (javoblar sayt bilan so'zma-so'z solishtiriladi).
import fs from 'node:fs'
import path from 'node:path'
import ts from 'typescript'

const APP = process.argv[2] ?? '../lingrow_flutter', DIR = 'src/lib/tilmo/'
const FILES = { words: 'w', grammar: 'g', explain: 'x', brain: 'b' }
const names = Object.keys(FILES).map(f => path.resolve(DIR + f + '.ts'))
const cfg = ts.parseJsonConfigFileContent(ts.readConfigFile('tsconfig.json', ts.sys.readFile).config, ts.sys, '.')
const program = ts.createProgram(names, { ...cfg.options, noEmit: true }), C = program.getTypeChecker(), K = ts.SyntaxKind
/** Import qilingan ma'lumot → ilovadagi o'zgaruvchi (js.dart). */
const DATA = { 'data/tutor/shakllar.json': '$shakllar', 'data/tutor/tanish.json': '$tanish', 'data/tutor/tilmo-bot.json': '$bot' }, EXTERN = { FEE: "$imtihon['fee']", SESSIONS: "$imtihon['sessions']" }
/** Qo'lda yozilgan mos keluvchilar (bit va bayt amallari, og'ir hisob). */
const OVERRIDE = { 'words:BITS': 'final dynamic w_BITS = $b64($tanish[\'data\']);', 'words:fnv': 'dynamic w_fnv(dynamic s, dynamic seed) => $fnvUnits(s, seed);', 'brain:fnv': 'dynamic b_fnv(dynamic s) => $fnvRunes(s);', 'brain:bytes': 'dynamic b_bytes(dynamic b) => $i8(b);', 'Tilmo.topic': "dynamic topic(dynamic text) => $topic(this.M, $slice($split(b_plain(text), ' '), 0, 24));" }
const RESERVED = new Set('is in assert final super var new default this null true false void with while do if else for switch case return class const enum extends rethrow'.split(' '))
const lit = s => "'" + s.replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\$/g, '\\$').replace(/\n/g, '\\n').replace(/\r/g, '\\r').replace(/\t/g, '\\t') + "'"
let tmp = 0
const fresh = () => `d${++tmp}_`
const fail = (n, m) => { const s = n.getSourceFile(), p = s.getLineAndCharacterOfPosition(n.getStart()); throw new Error(`${path.basename(s.fileName)}:${p.line + 1}: ${m}: ${ts.SyntaxKind[n.kind]} ${n.getText().slice(0, 90)}`) }

const modOf = file => Object.keys(FILES).find(f => path.resolve(DIR + f + '.ts') === path.resolve(file))
const isTop = d => { let p = d.parent; while (p && !ts.isSourceFile(p) && !ts.isFunctionLike(p) && !ts.isBlock(p) && !ts.isClassLike(p)) p = p.parent; return ts.isSourceFile(p) }
const CLASS = { Words: 'TilmoWords', Tilmo: 'TilmoMiya' }
function ident(n) {
  const t = n.text
  if (t === 'undefined') return 'null'
  if (t === 'Infinity') return 'double.infinity'
  let s = C.getSymbolAtLocation(n)
  if (ts.isShorthandPropertyAssignment(n.parent)) s = C.getShorthandAssignmentValueSymbol(n.parent)
  if (s && s.flags & ts.SymbolFlags.Alias) {
    const dec = s.declarations[0]; let imp = dec; while (!ts.isImportDeclaration(imp)) imp = imp.parent
    const from = imp.moduleSpecifier.text.replace('@/', '')
    if (DATA[from]) return DATA[from]
    if (EXTERN[t]) return EXTERN[t]
    s = C.getAliasedSymbol(s)
  }
  if (t === 'Boolean') return '$t'
  if (t === 'Number') return '$num'
  const d = s?.valueDeclaration
  if (d) { const m = modOf(d.getSourceFile().fileName); if (m && isTop(d)) return ts.isClassDeclaration(d) ? CLASS[t] : `${FILES[m]}_${t}` }
  return RESERVED.has(t) ? t + '_' : t
}
const local = t => (RESERVED.has(t) ? t + '_' : t)

const typeOf = n => C.getTypeAtLocation(n)
const flat = t => (t.isUnion() ? t.types.flatMap(flat) : [t])
const only = (n, f) => flat(typeOf(n)).every(t => t.flags & f)
const isBool = n => only(n, ts.TypeFlags.BooleanLike)
const isStr = n => only(n, ts.TypeFlags.StringLike), isNum = n => only(n, ts.TypeFlags.NumberLike)
const classOf = n => { const s = flat(typeOf(n)).map(t => t.symbol?.name).find(x => x === 'Words' || x === 'Tilmo'); return !!s }
const isRegex = n => flat(typeOf(n)).some(t => t.symbol?.name === 'RegExp'), isMatch = n => flat(typeOf(n)).some(t => /^RegExp(?:Match|Exec)Array$/.test(t.symbol?.name ?? ''))

/** Shart o'rnida. */
const cond = n => {
  if (ts.isParenthesizedExpression(n)) return `(${cond(n.expression)})`
  if (ts.isPrefixUnaryExpression(n) && n.operator === K.ExclamationToken) return `!${wrap(cond(n.operand))}`
  if (ts.isBinaryExpression(n) && n.operatorToken.kind === K.AmpersandAmpersandToken) return `(${cond(n.left)} && ${cond(n.right)})`
  if (ts.isBinaryExpression(n) && n.operatorToken.kind === K.BarBarToken) return `(${cond(n.left)} || ${cond(n.right)})`
  return isBool(n) ? ex(n) : `$t(${ex(n)})`
}
const wrap = s => (/^[\w$]+$|^\$?\w*\(.*\)$/.test(s) && !/\).*[&|?]/.test(s) ? s : `(${s})`)
const args = a => a.some(ts.isSpreadElement) ? `[${a.map(x => (ts.isSpreadElement(x) ? `...$it(${ex(x.expression)})` : ex(x))).join(', ')}]` : `[${a.map(ex).join(', ')}]`

/** a?.b(c).d zanjiri: null bo'lsa, qolgani hisoblanmaydi. */
function chain(n, k = s => s) {
  n = strip(n)
  const step = (target, optional, build) => {
    const go = t => { if (optional) { const o = fresh(); return `$opt(${t}, (${o}) => ${k(build(o))})` } return k(build(t)) }
    return ts.isOptionalChain(strip(target)) ? chain(target, go) : go(ex(target))
  }
  if (ts.isPropertyAccessExpression(n)) return step(n.expression, !!n.questionDotToken, t => prop(n, t))
  if (ts.isElementAccessExpression(n)) return step(n.expression, !!n.questionDotToken, t => `$at(${t}, ${ex(n.argumentExpression)})`)
  if (ts.isCallExpression(n)) { const f = strip(n.expression); if (ts.isPropertyAccessExpression(f)) return step(f.expression, !!f.questionDotToken, t => method(f, t, n)) }
  fail(n, 'zanjir')
}
const strip = n => { while (ts.isNonNullExpression(n) || ts.isAsExpression(n) || ts.isParenthesizedExpression(n)) n = n.expression; return n }

function prop(n, t) {
  const p = n.name.text
  if (p === 'length' || p === 'size') { if (p === 'length' || /^(?:Set|Map|ReadonlySet)$/.test(C.getTypeAtLocation(n.expression).symbol?.name ?? '') || /^(?:Set|Map)$/.test(flat(typeOf(n.expression)).map(x => x.symbol?.name).find(Boolean) ?? '')) return `$len(${t})` }
  if (n.expression.kind === K.ThisKeyword || classOf(n.expression)) return `${t}.${local(p)}`
  if (isRegex(n.expression) && (p === 'source' || p === 'flags')) return `${t}.${p}`
  if (isMatch(n.expression) && p === 'index') return `${t}.index`
  return `$at(${t}, ${lit(p)})`
}
const DIRECT = new Set(['get', 'set', 'has', 'add'])
function method(f, t, call) {
  const m = f.name.text, a = call.arguments
  if (f.expression.kind === K.ThisKeyword || classOf(f.expression)) return `${t}.${local(m)}(${a.map(ex).join(', ')})`
  // Ob'ekt ichidagi funksiya: v.forms.has(...) — Set, qolganlari umumiy yordamchi.
  if (['push', 'splice', 'concat'].includes(m)) return `$${m}(${[t, args(a)].join(', ')})`
  if (DIRECT.has(m) || /^(?:map|filter|find|findIndex|some|every|flatMap|flat|join|slice|sort|includes|indexOf|reduce|forEach|reverse|at|split|replace|trim|toLowerCase|toUpperCase|match|matchAll|startsWith|endsWith|charCodeAt|test|exec|fill|values|entries|keys)$/.test(m)) return `$${{ add: 'put', at: 'nth' }[m] ?? m}(${[t, ...a.map(ex)].join(', ')})`
  fail(call, 'metod ' + m)
}

function fnBody(params, body) {
  const pre = [], sig = [], opt = []
  for (const p of params) {
    if (p.dotDotDotToken) fail(p, 'rest')
    let name
    if (ts.isIdentifier(p.name)) name = local(p.name.text)
    else { name = fresh(); pre.push(...unpack(p.name, name)) }
    if (p.initializer) pre.unshift(`${name} ??= ${ex(p.initializer)};`)
    if (p.initializer || p.questionToken) opt.push('dynamic ' + name); else if (opt.length) opt.push('dynamic ' + name); else sig.push('dynamic ' + name)
  }
  const head = `(${[...sig, ...(opt.length ? [`[${opt.join(', ')}]`] : [])].join(', ')})`
  if (!ts.isBlock(body)) return pre.length ? `${head} { ${pre.join(' ')} return ${ex(body)}; }` : `${head} => ${ex(body)}`
  return `${head} { ${pre.join(' ')} ${body.statements.map(st).join('\n')} }`
}
/** Destrukturatsiya: naqsh → `final a = …;` qatorlari. */
function unpack(pat, src, kw = 'final dynamic') {
  const out = []
  pat.elements.forEach((e, i) => {
    if (ts.isOmittedExpression(e)) return
    const from = ts.isObjectBindingPattern(pat) ? `$at(${src}, ${lit((e.propertyName ?? e.name).text)})` : e.dotDotDotToken ? `$slice(${src}, ${i})` : `$at(${src}, ${i})`
    const val = e.initializer ? `${from} ?? ${ex(e.initializer)}` : from
    if (ts.isIdentifier(e.name)) out.push(`${kw} ${local(e.name.text)} = ${val};`)
    else { const t = fresh(); out.push(`final dynamic ${t} = ${val};`, ...unpack(e.name, t, kw)) }
  })
  return out
}
function decls(list, top) {
  const kw = list.flags & ts.NodeFlags.Const ? 'final dynamic' : 'dynamic', out = []
  for (const d of list.declarations) {
    if (!ts.isIdentifier(d.name)) { if (top) fail(d, 'yuqori darajadagi naqsh'); const t = fresh(); out.push(`final dynamic ${t} = ${ex(d.initializer)};`, ...unpack(d.name, t, kw)); continue }
    const name = top ?? '', id = name ? `${name}_${d.name.text}` : local(d.name.text)
    out.push(d.initializer ? `${kw} ${id} = ${ex(d.initializer)};` : `dynamic ${id};`)
  }
  return out
}

const BIN = { [K.EqualsEqualsEqualsToken]: '==', [K.ExclamationEqualsEqualsToken]: '!=', [K.LessThanToken]: '<', [K.GreaterThanToken]: '>', [K.LessThanEqualsToken]: '<=', [K.GreaterThanEqualsToken]: '>=', [K.MinusToken]: '-', [K.AsteriskToken]: '*', [K.SlashToken]: '/', [K.PercentToken]: '%', [K.QuestionQuestionToken]: '??', [K.AmpersandToken]: '&', [K.BarToken]: '|', [K.GreaterThanGreaterThanToken]: '>>', [K.LessThanLessThanToken]: '<<', [K.PlusEqualsToken]: '+=', [K.QuestionQuestionEqualsToken]: '??=' }
function lhs(n) { n = strip(n); if (ts.isIdentifier(n)) return ident(n); if (ts.isPropertyAccessExpression(n)) return n.expression.kind === K.ThisKeyword ? `this.${n.name.text}` : `${ex(n.expression)}[${lit(n.name.text)}]`; if (ts.isElementAccessExpression(n)) return `${ex(n.expression)}[${ex(n.argumentExpression)}]`; fail(n, 'chap tomon') }

let ex = function (n) {
  switch (n.kind) {
    case K.ParenthesizedExpression: return `(${ex(n.expression)})`
    case K.NonNullExpression: case K.AsExpression: return ts.isOptionalChain(strip(n)) ? chain(n) : ex(n.expression)
    case K.StringLiteral: case K.NoSubstitutionTemplateLiteral: return lit(n.text)
    case K.NumericLiteral: return n.getText()
    case K.TrueKeyword: return 'true'
    case K.FalseKeyword: return 'false'
    case K.NullKeyword: return 'null'
    case K.ThisKeyword: return 'this'
    case K.Identifier: return ident(n)
    case K.RegularExpressionLiteral: { const m = /^\/([\s\S]*)\/([a-z]*)$/.exec(n.text); return `$re(${lit(m[1])}, '${m[2]}')` }
    case K.TemplateExpression: return `$j([${[n.head.text && lit(n.head.text), ...n.templateSpans.flatMap(s => [ex(s.expression), s.literal.text && lit(s.literal.text)])].filter(Boolean).join(', ')}])`
    case K.ArrayLiteralExpression: return `<dynamic>[${n.elements.map(e => (ts.isSpreadElement(e) ? `...$it(${ex(e.expression)})` : ex(e))).join(', ')}]`
    case K.ObjectLiteralExpression: return `<String, dynamic>{${n.properties.map(p => {
      if (ts.isSpreadAssignment(p)) return `...$obj(${ex(p.expression)})`
      if (ts.isShorthandPropertyAssignment(p)) return `${lit(p.name.text)}: ${ident(p.name)}`
      if (ts.isPropertyAssignment(p)) return `${ts.isComputedPropertyName(p.name) ? ex(p.name.expression) : lit(p.name.text)}: ${ex(p.initializer)}`
      fail(p, 'xossa')
    }).join(', ')}}`
    case K.ArrowFunction: {
      // Parametrning standart qiymati bo'lgan `() => …`: JS ortiqcha argument bilan ham chaqiradi.
      const want = ts.isParameter(n.parent) && !n.parameters.length ? C.getContextualType(n)?.getCallSignatures()[0]?.parameters.length ?? 0 : 0
      return want ? `((${Array.from({ length: want }, (_, i) => `dynamic a${i}_`).join(', ')}) => ${ex(n.body)})` : `(${fnBody(n.parameters, n.body)})`
    }
    case K.ConditionalExpression: return `(${cond(n.condition)} ? ${ex(n.whenTrue)} : ${ex(n.whenFalse)})`
    case K.PrefixUnaryExpression: return n.operator === K.ExclamationToken ? `!${wrap(cond(n.operand))}` : `${ts.tokenToString(n.operator)}${ex(n.operand)}`
    case K.PostfixUnaryExpression: return `${lhs(n.operand)}${ts.tokenToString(n.operator)}`
    case K.PropertyAccessExpression: case K.ElementAccessExpression:
      if (ts.isOptionalChain(n)) return chain(n)
      return ts.isPropertyAccessExpression(n) ? prop(n, ex(n.expression)) : `$at(${ex(n.expression)}, ${ex(n.argumentExpression)})`
    case K.NewExpression: {
      const c = n.expression.text, a = (n.arguments ?? []).map(ex)
      if (c === 'Set') return `$newSet(${a[0] ?? ''})`
      if (c === 'Map') return `$newMap(${a[0] ?? ''})`
      if (c === 'RegExp') return `$re(${a[0]}, ${a[1] ?? "''"})`
      if (c === 'Float32Array') return `Float32List(${a[0]})`
      const cls = Object.keys(CLASS).find(x => x === c)
      return cls ? `${CLASS[cls]}(${a.join(', ')})` : fail(n, 'new')
    }
    case K.CallExpression: {
      const f = strip(n.expression), a = n.arguments
      if (ts.isOptionalChain(n)) return chain(n)
      if (ts.isPropertyAccessExpression(f)) {
        const o = f.expression.getText(), m = f.name.text
        if (o === 'Math') return a.some(ts.isSpreadElement) ? `$math_${m}(${args(a)})` : `$math_${m}([${a.map(ex).join(', ')}])`
        if (o === 'Object' || o === 'Array' || o === 'Date') return `$${o}_${m}(${a.map(ex).join(', ')})`
        if (/^new Intl\.DateTimeFormat/.test(o)) { const locale = strip(f.expression).arguments[0], iso = strip(a[0]).arguments[0].left; return `$kunOy(${ex(locale)}, ${ex(iso)})` }
        return method(f, ex(f.expression), n)
      }
      if (a.some(ts.isSpreadElement)) return `$apply(${ex(f)}, ${args(a)})`
      if (ts.isIdentifier(f) && f.text === 'Number') return `$num(${ex(a[0])})`
      if (ts.isIdentifier(f) && f.text === 'String') return `$j([${ex(a[0])}])`
      if (ts.isIdentifier(f) && f.text === 'Array') return `$newArray(${ex(a[0])})`
      return `${ts.isIdentifier(f) ? ident(f) : ex(f)}(${a.map(ex).join(', ')})`
    }
    case K.BinaryExpression: {
      const op = n.operatorToken.kind
      if (op === K.AmpersandAmpersandToken) return isBool(n.left) && isBool(n.right) ? `(${ex(n.left)} && ${ex(n.right)})` : `$and(${ex(n.left)}, () => ${ex(n.right)})`
      if (op === K.BarBarToken) return isBool(n.left) && isBool(n.right) ? `(${ex(n.left)} || ${ex(n.right)})` : `$or(${ex(n.left)}, () => ${ex(n.right)})`
      if (op === K.EqualsToken) { if (ts.isArrayLiteralExpression(n.left)) { const t = fresh(); return `(() { final dynamic ${t} = ${ex(n.right)}; ${n.left.elements.map((e, i) => `${lhs(e)} = ${t}[${i}];`).join(' ')} })()` } return `${lhs(n.left)} = ${ex(n.right)}` }
      if (op === K.PlusToken) return (isStr(n.left) && isStr(n.right)) || (isNum(n.left) && isNum(n.right)) ? `(${ex(n.left)} + ${ex(n.right)})` : `$add(${ex(n.left)}, ${ex(n.right)})`
      if (op === K.PlusEqualsToken || op === K.QuestionQuestionEqualsToken) return `${lhs(n.left)} ${BIN[op]} ${ex(n.right)}`
      if (op === K.GreaterThanGreaterThanGreaterThanToken && n.right.getText() === '0') return `(${ex(n.left)} & 0xffffffff)`
      if (!BIN[op]) fail(n, 'amal')
      return `(${ex(n.left)} ${BIN[op]} ${ex(n.right)})`
    }
    case K.TypeOfExpression: fail(n, 'typeof')
  }
  fail(n, 'ifoda')
}
// typeof x === 'string'
const exBase = ex
ex = n => (ts.isBinaryExpression(n) && ts.isTypeOfExpression(n.left) ? `(${exBase(n.left.expression)} is String)` : exBase(n))

const block = n => (ts.isBlock(n) ? `{ ${n.statements.map(st).join('\n')} }` : `{ ${st(n)} }`)
function st(n) {
  switch (n.kind) {
    case K.VariableStatement: return decls(n.declarationList).join('\n')
    case K.ExpressionStatement: return ex(n.expression) + ';'
    case K.ReturnStatement: return n.expression ? `return ${ex(n.expression)};` : 'return null;'
    case K.IfStatement: return `if (${cond(n.expression)}) ${block(n.thenStatement)}${n.elseStatement ? ` else ${ts.isIfStatement(n.elseStatement) ? st(n.elseStatement) : block(n.elseStatement)}` : ''}`
    case K.Block: return block(n)
    case K.WhileStatement: return `while (${cond(n.expression)}) ${block(n.statement)}`
    case K.ForStatement: {
      const init = n.initializer ? decls(n.initializer) : []
      if (init.length === 1) return `for (${init[0]} ${n.condition ? cond(n.condition) : ''}; ${n.incrementor ? ex(n.incrementor) : ''}) ${block(n.statement)}`
      return `for (dynamic ${n.initializer.declarations.map(d => `${d.name.text} = ${ex(d.initializer)}`).join(', ')}; ${cond(n.condition)}; ${ex(n.incrementor)}) ${block(n.statement)}`
    }
    case K.ForOfStatement: {
      const d = n.initializer.declarations[0].name, v = ts.isIdentifier(d) ? local(d.text) : fresh(), pre = ts.isIdentifier(d) ? '' : unpack(d, v).join(' ')
      return `for (final dynamic ${v} in $it(${ex(n.expression)})) { ${pre} ${ts.isBlock(n.statement) ? n.statement.statements.map(st).join('\n') : st(n.statement)} }`
    }
    case K.ContinueStatement: return 'continue;'
    case K.BreakStatement: return 'break;'
    case K.EmptyStatement: return ''
    case K.SwitchStatement: return `switch (${ex(n.expression)}) { ${n.caseBlock.clauses.map(c => `case ${ex(c.expression)}: ${c.statements.map(st).join('\n')}`).join('\n')} }`
  }
  fail(n, 'gap')
}

function cls(n) {
  const out = [], ctor = n.members.find(ts.isConstructorDeclaration)
  const fields = ctor.parameters.filter(p => p.modifiers?.length).map(p => `dynamic ${p.name.text};`)
  for (const m of n.members) {
    if (ts.isPropertyDeclaration(m)) fields.push(`dynamic ${m.name.text}${m.initializer ? ` = ${ex(m.initializer)}` : ''};`)
    else if (ts.isMethodDeclaration(m)) out.push(OVERRIDE[`${n.name.text}.${m.name.text}`] ?? `dynamic ${local(m.name.text)}${fnBody(m.parameters, m.body)}`)
  }
  const req = ctor.parameters.filter(p => !p.initializer), opt = ctor.parameters.filter(p => p.initializer), own = p => (p.modifiers?.length ? `this.${p.name.text}` : `dynamic ${p.name.text}`)
  const head = `${CLASS[n.name.text]}(${[...req.map(own), ...(opt.length ? [`[${opt.map(own).join(', ')}]`] : [])].join(', ')})`
  // Konstruktor ichida parametr nomi maydon bilan bir xil: this.K dan o'qiladi.
  return `class ${CLASS[n.name.text]} {\n${fields.join('\n')}\n${head} { ${opt.map(p => `this.${p.name.text} ??= ${ex(p.initializer)};`).join(' ')} ${ctor.body.statements.map(st).join('\n')} }\n${out.join('\n')}\n}`
}

const topFn = (name, f) => { const b = fnBody(f.parameters, f.body); return `dynamic ${name}${b}${/^\([^)]*\) => /.test(b) ? ';' : ''}` }
const out = []
for (const [f, pre] of Object.entries(FILES)) {
  const src = program.getSourceFile(path.resolve(DIR + f + '.ts'))
  out.push(`// ─── ${f}.ts ───`)
  for (const s of src.statements) {
    if (ts.isImportDeclaration(s) || ts.isInterfaceDeclaration(s) || ts.isTypeAliasDeclaration(s) || ts.isExportDeclaration(s)) continue
    if (ts.isVariableStatement(s)) {
      for (const d of s.declarationList.declarations) {
        const key = `${f}:${d.name.text}`
        if (OVERRIDE[key]) { out.push(OVERRIDE[key]); continue }
        // Yuqori darajadagi funksiya — oddiy Dart funksiyasi (tezroq va o'qishga oson).
        if (d.initializer && ts.isArrowFunction(d.initializer)) out.push(topFn(`${pre}_${d.name.text}`, d.initializer))
        else out.push(...decls({ flags: s.declarationList.flags, declarations: [d] }, pre))
      }
    } else if (ts.isFunctionDeclaration(s)) out.push(topFn(`${pre}_${s.name.text}`, s))
    else if (ts.isClassDeclaration(s)) out.push(cls(s))
    else fail(s, 'yuqori daraja')
  }
}
const text = out.join('\n\n')
const dir = path.join(APP, 'lib/data/tilmo'), assets = path.join(APP, 'assets/data/tilmo')
fs.mkdirSync(dir, { recursive: true }); fs.mkdirSync(assets, { recursive: true })
fs.writeFileSync(path.join(dir, 'miya.g.dart'), `// AVTOMATIK YARATILGAN — qo'lda o'zgartirmang. Manba: LingRow-UZ-main/src/lib/tilmo/*.ts
// Yangilash: LingRow-UZ-main ichida \`node scripts/tilmo/dart.mjs\`.
// ignore_for_file: type=lint, unused_local_variable, unused_element, dead_code, unnecessary_cast
import 'js.dart';

${text}
`)
for (const f of ['bilim', 'model', 'shakllar', 'tanish']) fs.copyFileSync(`src/data/tutor/${f}.json`, path.join(assets, f + '.json'))
fs.copyFileSync('src/data/tutor/tilmo-bot.json', path.join(APP, 'assets/data/tilmo_bot.json'))
const ml = fs.readFileSync('src/data/multilevel/index.ts', 'utf8')
fs.writeFileSync(path.join(assets, 'imtihon.json'), JSON.stringify({ fee: /FEE = '([^']+)'/.exec(ml)[1], sessions: [...ml.matchAll(/register: \['([\d-]+)', '([\d-]+)'\], exam: \['([\d-]+)', '([\d-]+)'\]/g)].map(m => ({ register: [m[1], m[2]], exam: [m[3], m[4]] })) }))
console.log(`miya.g.dart: ${(text.length / 1024).toFixed(0)} KB`)
