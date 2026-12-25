import { spawnSync } from 'node:child_process'
import { mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { build } from 'vite'
const out = mkdtempSync(join(tmpdir(), 'tilmo-'))
await build({ root: process.cwd(), configFile: false, logLevel: 'error', publicDir: false, resolve: { alias: { '@': process.cwd() + '/src' } }, ssr: { noExternal: true }, build: { target: 'node22', ssr: `scripts/tilmo/${process.argv[2] === 'namuna' ? 'namuna' : 'sinov'}.ts`, outDir: out, rollupOptions: { output: { entryFileNames: 'sinov.mjs', inlineDynamicImports: true } } } })
const r = spawnSync(process.execPath, [join(out, 'sinov.mjs'), ...process.argv.slice(2)], { stdio: 'inherit' })
rmSync(out, { recursive: true, force: true })
process.exit(r.status ?? 1)
