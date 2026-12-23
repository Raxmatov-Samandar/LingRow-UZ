// Edge function: AI Writing grader (Claude Haiku)
// POST /functions/v1/grade-writing  { text: string, prompt?: string, level?: 'A1'|'A2'|'B1'|'B2'|'C1' }
// level berilsa — o'quv dasturi blokidagi qisqa topshiriq: o'sha CEFR darajasi talabiga nisbatan
// baholanadi (IELTS shkalasida emas), izohlar o'zbekcha.
// → { score, accuracy, fluency, pronunciation, feedback }

import { corsHeaders, jsonResponse, preflight, serverError } from '../_shared/cors.ts';
import { getCallerUser, serviceClient }         from '../_shared/supabase.ts';
import { chat, extractJson }                    from '../_shared/anthropic.ts';
import { limitResponse, returnAiUse, takeAiUse }                         from '../_shared/rateLimit.ts';
import { cleanResult, ML_SCHEMA, writingPrompt, type MlResult } from '../_shared/multilevel.ts';

interface AiResponse {
  score: number;
  accuracy: number;
  fluency: number;
  style: number;
  feedback: Array<{ type: 'grammar'|'vocabulary'|'style'; line?: number; problem: string; suggestion: string }>;
  band_estimate?: number;
}

const SYSTEM = `You are an IELTS Writing examiner. Given an essay, return a single JSON object:
{
  "score": 0-100,
  "accuracy": 0-100,        // grammatical accuracy
  "fluency": 0-100,         // coherence & cohesion
  "style": 0-100,           // lexical resource
  "band_estimate": 4-9,
  "feedback": [
    { "type": "grammar"|"vocabulary"|"style", "line": <int|null>, "problem": "<short>", "suggestion": "<short>" }
  ]
}
Limit feedback to 5 most impactful items. Output JSON only — no prose, no fences.`;

const LEVELS = ['A1', 'A2', 'B1', 'B2', 'C1'];

// Blok topshirig'i: kichik daraja uchun ham adolatli ball (A1 o'quvchining 4 gapi IELTS bilan o'lchanmaydi).
const levelSystem = (level: string) => `You are a supportive English teacher marking a short writing task for a learner at CEFR ${level}.
Judge the text against what is realistically expected at ${level}, not against IELTS. A text that answers the task clearly
with mostly correct ${level} grammar and vocabulary should score 70-85; only near-perfect work above 90; off-topic or
mostly incomprehensible text below 40. Return a single JSON object:
{
  "score": 0-100,          // overall, relative to ${level}
  "accuracy": 0-100,       // grammar for ${level}
  "fluency": 0-100,        // task achievement & organisation
  "style": 0-100,          // vocabulary range for ${level}
  "band_estimate": 3-9,
  "feedback": [
    { "type": "grammar"|"vocabulary"|"style", "line": <int|null>, "problem": "<short, in Uzbek (Latin)>", "suggestion": "<corrected English + short Uzbek note>" }
  ]
}
Limit feedback to 4 most useful items. Output JSON only — no prose, no fences.`;

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return preflight();

  let giveBack = async () => {};
  try {
    const user = await getCallerUser(req);
    if (!user) return jsonResponse({ error: 'unauthorized' }, { status: 401, headers: corsHeaders });

    const sb = serviceClient();

    const { text, prompt, level, mode, task, group } = await req.json();
    const cefr = typeof level === 'string' && LEVELS.includes(level) ? level : null;
    if (!text || typeof text !== 'string' || text.length < 20) {
      return jsonResponse({ error: 'text must be ≥20 chars' }, { status: 400 });
    }
    if (text.length > 6000) {
      return jsonResponse({ error: 'text too long (max 6000 chars)' }, { status: 400 });
    }

    const use = await takeAiUse(sb, user.id, 'check', group);
    if (!use.ok) return limitResponse(req, 'check', use);
    giveBack = () => returnAiUse(sb, user.id, 'check', use, group);

    // Milliy sertifikat: rasmiy mezon bo'yicha ball (0–5 yoki 0–6), boshqa rejimlarga ta'sir qilmaydi.
    if (mode === 'multilevel') {
      const ml = writingPrompt(task, text);
      if (!ml) return jsonResponse({ error: 'unknown task' }, { status: 400 });
      const { text: out } = await chat([{ role: 'user', content: `Task:\n${String(prompt ?? '').slice(0, 2000)}\n\n${ml.note}\n\nCandidate's answer:\n${text}` }], { system: ml.system, maxTokens: 1600, temperature: 0, effort: 'medium', schema: ML_SCHEMA });
      const result = cleanResult(extractJson<Partial<MlResult>>(out), task);
      await sb.from('ai_feedback').insert({ user_id: user.id, kind: 'writing', prompt: `multilevel ${task}`, submission: text, score: Math.round((result.mark / (task === 'w3' ? 6 : 5)) * 100), feedback: result });
      return jsonResponse(result);
    }

    const userMsg = prompt
      ? `Topic: ${prompt}\n\nEssay:\n${text}`
      : `Essay:\n${text}`;

    const { text: aiText } = await chat([{ role: 'user', content: userMsg }], {
      system: cefr ? levelSystem(cefr) : SYSTEM, maxTokens: 1024, temperature: 0.1,
    });

    const data = extractJson<AiResponse>(aiText);

    // Persist
    await sb.from('ai_feedback').insert({
      user_id:       user.id,
      kind:          'writing',
      prompt:        prompt ?? null,
      submission:    text,
      score:         data.score,
      accuracy:      data.accuracy,
      fluency:       data.fluency,
      pronunciation: data.style,            // reuse column for "style" in writing
      feedback:      data,
    });

    return jsonResponse({
      score:         data.score,
      accuracy:      data.accuracy,
      fluency:       data.fluency,
      pronunciation: data.style,
      band_estimate: data.band_estimate,
      feedback:      data.feedback.map(f => `${f.type[0].toUpperCase() + f.type.slice(1)}: ${f.problem} → ${f.suggestion}`),
    });
  } catch (e) {
    await giveBack().catch(() => {});
    return serverError(e);
  }
});
