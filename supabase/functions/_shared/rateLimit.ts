// Shared daily-quota guard for the AI endpoints (ielts-tutor, grade-writing,
// grade-speaking). Every one of them already writes a row to ai_feedback per
// call, so that table doubles as the usage counter — no new schema needed.
import type { SupabaseClient } from 'jsr:@supabase/supabase-js@2';
import { jsonResponse } from './cors.ts';

/** Returns true if the user is still under their daily AI-call quota. */
export async function underAiQuota(sb: SupabaseClient, userId: string, limit = 50): Promise<boolean> {
  const { count } = await sb
    .from('ai_feedback')
    .select('id', { count: 'exact', head: true })
    .eq('user_id', userId)
    .gte('created_at', new Date(Date.now() - 24 * 60 * 60_000).toISOString());
  return (count ?? 0) < limit;
}

// ── Daily allowance by tariff (migration 0047) ───────────────────────────────

/** 'check' = Writing / Speaking marking, 'chat' = AI Tutor question. */
export type AiKind = 'check' | 'chat';
export interface AiUse { ok: boolean; used: number; limit: number; paid: boolean; /** Taken from the allowance, so a failed call gives it back. */ counted: boolean }

/** Parts of one certificate mock carry the same id and count as one check. */
const groupId = (group: unknown) => (typeof group === 'string' && /^[\w-]{8,40}$/.test(group) ? group : null);

/** Takes one use from today's allowance. Before 0047 is applied the old limit of 50 a day still works. */
export async function takeAiUse(sb: SupabaseClient, userId: string, kind: AiKind, group?: unknown): Promise<AiUse> {
  const { data, error } = await sb.rpc('take_ai_use', { p_user: userId, p_kind: kind, p_group: groupId(group) });
  if (error) {
    console.error('take_ai_use', error.message);
    return { ok: await underAiQuota(sb, userId), used: 0, limit: 50, paid: false, counted: false };
  }
  return { ...data, counted: data.ok };
}

/** The AI did not answer: the learner keeps the use. */
export async function returnAiUse(sb: SupabaseClient, userId: string, kind: AiKind, use: AiUse, group?: unknown) {
  if (use.counted) await sb.rpc('return_ai_use', { p_user: userId, p_kind: kind, p_group: groupId(group) });
}

/**
 * The website (browsers always send Origin) shows "today's checks are used up". The Android
 * app up to build 12 knows only "AI is not available" (5xx) and then accepts block tasks
 * without a mark, so it gets a 503 and nobody is stuck on a block.
 */
export function limitResponse(req: Request, kind: AiKind, use: AiUse): Response {
  return jsonResponse({ error: 'daily_limit', code: 'daily_limit', kind, limit: use.limit, paid: use.paid }, { status: req.headers.has('origin') ? 429 : 503 });
}
