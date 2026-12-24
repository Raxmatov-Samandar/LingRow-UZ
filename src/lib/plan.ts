// Tariff, today's AI allowance and one-time codes (supabase/migrations/0047_access_codes.sql).
import { supabase } from '@/lib/supabase'
import { isMockMode } from '@/lib/api'
import { getLang } from '@/i18n'
import { useAuth } from '@/store/auth'
import type { Plan } from '@/types'

export interface Usage { used: number; limit: number }
export interface FamilyChild { id: string; name: string; /** One of the first three linked children. */ covered: boolean; check: Usage }
export interface MyPlan { plan: Plan; until: string | null; /** Opened by a parent's Family tariff. */ from_parent?: boolean; check: Usage; chat: Usage; /** Only for a parent account. */ children?: FamilyChild[] }
/** Allowance per day; the server has the same numbers in ai_daily_limit(). */
export const LIMITS = { free: { check: 3, chat: 5 }, paid: { check: 20, chat: 30 } } as const
/** Premium — one learner, Family — a parent and up to FAMILY_CHILDREN children (migration 0048). */
export const PAID_PLANS = ['premium', 'family'] as const
export type PaidPlan = (typeof PAID_PLANS)[number]
export const FAMILY_CHILDREN = 3
/** Text key of a tariff's name; the older names (kids, teen, ielts, corporate) are shown as Premium. */
export const planKey = (plan: Plan) => `ui.par.plan_${plan === 'free' || plan === 'family' ? plan : 'premium'}`
export const longDate = (iso: string) => { const l = getLang(); return new Date(iso).toLocaleDateString(l === 'uz' ? 'uz-Latn-UZ' : l, { day: 'numeric', month: 'long', year: 'numeric' }) }

export type RedeemStatus = 'ok' | 'wrong' | 'used' | 'yours' | 'expired' | 'too_many' | 'parent_only' | 'learner_only'
export interface Redeemed { status: RedeemStatus; plan?: Plan; days?: number; until?: string }

export interface AccessCode {
  id: string; code: string; plan: Plan; days: number; note: string | null
  use_before: string; created_at: string; blocked_at: string | null; redeemed_at: string | null; redeemed_email: string | null
}
export type CodeState = 'free' | 'used' | 'blocked' | 'expired'
export const codeState = (c: AccessCode): CodeState => (c.redeemed_at ? 'used' : c.blocked_at ? 'blocked' : new Date(c.use_before) < new Date() ? 'expired' : 'free')

/** Typed or pasted text → "LR-ABCDE-FGHJK". */
export function formatCode(text: string): string {
  const raw = text.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 12)
  return [raw.slice(0, 2), raw.slice(2, 7), raw.slice(7)].filter(Boolean).join('-')
}
export const isFullCode = (text: string) => text.replace(/[^A-Z0-9]/gi, '').length === 12

const KEY = 'lr-mock-codes'
const mockCodes = (): AccessCode[] => JSON.parse(localStorage.getItem(KEY) ?? '[]')
const saveMock = (rows: AccessCode[]) => localStorage.setItem(KEY, JSON.stringify(rows))
const day = 86_400_000
const iso = (ms: number) => new Date(ms).toISOString()

async function rpc<T>(name: string, args?: Record<string, unknown>): Promise<T> {
  const { data, error } = await supabase!.rpc(name, args)
  if (error) throw error
  return data as T
}

export const plans = {
  async mine(): Promise<MyPlan> {
    if (!isMockMode) return rpc('my_plan')
    const used = mockCodes().filter(c => c.redeemed_at), until = used.length ? iso(Date.now() + used.reduce((n, c) => n + c.days, 0) * day) : null
    const l = until ? LIMITS.paid : LIMITS.free
    const parent = useAuth.getState().user?.role === 'parent', kid = (n: number) => ({ used: n, limit: (until && n <= FAMILY_CHILDREN ? LIMITS.paid : LIMITS.free).check })
    return { plan: used[0]?.plan ?? 'free', until, check: { used: 1, limit: l.check }, chat: { used: 2, limit: l.chat }, children: parent ? ['Aziza', 'Bekzod', 'Dilshod', 'Malika'].map((name, i) => ({ id: name, name, covered: i < FAMILY_CHILDREN, check: kid(i + 1) })) : [] }
  },

  async redeem(code: string): Promise<Redeemed> {
    if (!isMockMode) return rpc('redeem_access_code', { p_code: code })
    const raw = code.replace(/[^A-Z0-9]/gi, '').toUpperCase(), rows = mockCodes(), c = rows.find(r => r.code === raw)
    const state = c ? codeState(c) : 'blocked'
    if (!c || state !== 'free') return { status: state === 'used' ? 'yours' : state === 'expired' ? 'expired' : 'wrong' }
    const parent = useAuth.getState().user?.role === 'parent'
    if (parent !== (c.plan === 'family')) return { status: parent ? 'learner_only' : 'parent_only' }
    c.redeemed_at = iso(Date.now()); c.redeemed_email = 'test@example.com'; saveMock(rows)
    return { status: 'ok', plan: c.plan, days: c.days, until: (await plans.mine()).until! }
  },

  /** Dev Panel (administrator only, checked by the database). */
  async create(o: { count: number; plan: PaidPlan; days: number; note: string; useDays: number }): Promise<string[]> {
    if (!isMockMode) return rpc('admin_create_codes', { p_count: o.count, p_plan: o.plan, p_days: o.days, p_note: o.note || null, p_use_days: o.useDays })
    const abc = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', made = Array.from({ length: o.count }, () => 'LR' + Array.from(crypto.getRandomValues(new Uint8Array(10)), b => abc[b % 32]).join(''))
    saveMock([...made.map(code => ({ id: crypto.randomUUID(), code, plan: o.plan, days: o.days, note: o.note || null, use_before: iso(Date.now() + o.useDays * day), created_at: iso(Date.now()), blocked_at: null, redeemed_at: null, redeemed_email: null })), ...mockCodes()])
    return made
  },
  async list(): Promise<AccessCode[]> { return isMockMode ? mockCodes() : (await rpc<AccessCode[] | null>('admin_list_codes')) ?? [] },
  async block(id: string, blocked: boolean): Promise<void> {
    if (!isMockMode) return rpc('admin_block_code', { p_id: id, p_blocked: blocked })
    saveMock(mockCodes().map(c => (c.id === id ? { ...c, blocked_at: blocked ? iso(Date.now()) : null } : c)))
  },
}
