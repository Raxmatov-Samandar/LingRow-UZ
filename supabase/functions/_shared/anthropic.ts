// Tiny Anthropic Messages API helper for edge functions.
// Reference: https://docs.anthropic.com/en/api/messages
const API = 'https://api.anthropic.com/v1/messages';

/**
 * Default model for quality-sensitive work (tutor chat, writing grading).
 * Override per project with the ANTHROPIC_MODEL secret.
 */
const MODEL = Deno.env.get('ANTHROPIC_MODEL') ?? 'claude-sonnet-5';

/**
 * Cheap model for throwaway text where quality barely moves the product —
 * e.g. the two-sentence Error-DNA encouragement. Roughly half the cost of
 * Sonnet, and the deterministic scores are the real output anyway.
 */
export const CHEAP_MODEL = 'claude-haiku-4-5';

/**
 * Claude 4.7 and later reject `temperature` with a 400; they are steered with
 * `effort` instead. They also think before answering, and that thinking counts
 * towards max_tokens, so those requests get extra room.
 */
const takesTemperature = (model: string) => /^claude-3|-4-[0-6](?!\d)/.test(model);
const THINKING_ROOM = 4000;

export interface AiMessage { role: 'user' | 'assistant'; content: string; }

export async function chat(
  messages: AiMessage[],
  opts?: {
    system?: string; maxTokens?: number; temperature?: number; model?: string;
    /** How carefully newer models work; default is low (chat, short tasks). */
    effort?: 'low' | 'medium' | 'high';
    /** JSON schema the answer must match. */
    schema?: Record<string, unknown>;
  },
) {
  const apiKey = Deno.env.get('ANTHROPIC_API_KEY');
  if (!apiKey) throw new Error('ANTHROPIC_API_KEY not configured');

  const model = opts?.model ?? MODEL, maxTokens = opts?.maxTokens ?? 1024, older = takesTemperature(model);
  const outputConfig = {
    ...(older ? {} : { effort: opts?.effort ?? 'low' }),
    ...(opts?.schema ? { format: { type: 'json_schema', schema: opts.schema } } : {}),
  };
  const res = await fetch(API, {
    method: 'POST',
    headers: {
      'Content-Type':      'application/json',
      'x-api-key':         apiKey,
      'anthropic-version': '2023-06-01',
    },
    body: JSON.stringify({
      model,
      max_tokens: older ? maxTokens : maxTokens + THINKING_ROOM,
      ...(older ? { temperature: opts?.temperature ?? 0.2 } : {}),
      ...(Object.keys(outputConfig).length ? { output_config: outputConfig } : {}),
      system: opts?.system,
      messages,
    }),
  });

  if (!res.ok) {
    const txt = await res.text();
    throw new Error(`Anthropic ${res.status}: ${txt}`);
  }
  const data = await res.json();
  if (data.stop_reason === 'refusal' || data.stop_reason === 'max_tokens') throw new Error(`Anthropic 200: stopped (${data.stop_reason})`);
  // Concatenate text blocks
  const text = (data.content ?? [])
    .filter((c: { type: string }) => c.type === 'text')
    .map((c: { text: string }) => c.text)
    .join('\n');
  return { text, raw: data };
}

/** Parse a JSON object out of the model response (ignores ```json fences and any text around it). */
export function extractJson<T = unknown>(text: string): T {
  return JSON.parse(text.slice(text.indexOf('{'), text.lastIndexOf('}') + 1)) as T;
}
