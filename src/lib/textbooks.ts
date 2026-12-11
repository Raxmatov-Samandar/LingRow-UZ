// =============================================================================
// Maktab darsliklari (DTM fan sahifalari). Jadval + bucket: migratsiya 0038.
// =============================================================================
import { supabase } from '@/lib/supabase'
import { isMockMode } from '@/lib/api'
import type { DtmSubject } from '@/store/devContent'

export interface Textbook {
  id: string
  subject: DtmSubject
  grade: number
  title: string
  pdf_url: string | null
  pdf_filename: string | null
  pdf_size: number | null
  external_url: string | null
  created_at: string
}

export const GRADES = [5, 6, 7, 8, 9, 10, 11] as const
const BUCKET = 'school-textbooks'

let mock: Textbook[] = []

export const textbooks = {
  async list(subject?: DtmSubject): Promise<Textbook[]> {
    if (isMockMode || !supabase) return mock.filter(b => !subject || b.subject === subject)
    let q = supabase.from('school_textbooks').select('*').order('grade').order('title')
    if (subject) q = q.eq('subject', subject)
    const { data, error } = await q
    if (error) throw error
    return (data ?? []) as Textbook[]
  },

  /** PDF fayl yoki https havola (bittasi shart). */
  async add(input: { subject: DtmSubject; grade: number; title: string; file?: File | null; url?: string }): Promise<void> {
    const title = input.title.trim()
    const url = input.url?.trim() || null
    if (isMockMode || !supabase) {
      mock = [...mock, {
        id: crypto.randomUUID(), subject: input.subject, grade: input.grade, title,
        pdf_url: input.file ? URL.createObjectURL(input.file) : null,
        pdf_filename: input.file?.name ?? null, pdf_size: input.file?.size ?? null,
        external_url: url, created_at: new Date().toISOString(),
      }]
      return
    }
    let pdf_url: string | null = null
    if (input.file) {
      const path = `${input.subject}/${input.grade}/${crypto.randomUUID()}.pdf`
      const up = await supabase.storage.from(BUCKET).upload(path, input.file, { contentType: 'application/pdf' })
      if (up.error) throw up.error
      pdf_url = supabase.storage.from(BUCKET).getPublicUrl(path).data.publicUrl
    }
    const { error } = await supabase.from('school_textbooks').insert({
      subject: input.subject, grade: input.grade, title,
      pdf_url, pdf_filename: input.file?.name ?? null, pdf_size: input.file?.size ?? null,
      external_url: url,
    })
    if (error) throw error
  },

  async remove(b: Textbook): Promise<void> {
    if (isMockMode || !supabase) {
      mock = mock.filter(x => x.id !== b.id)
      return
    }
    if (b.pdf_url) {
      const marker = `/${BUCKET}/`
      const i = b.pdf_url.indexOf(marker)
      if (i >= 0) await supabase.storage.from(BUCKET).remove([b.pdf_url.slice(i + marker.length)])
    }
    const { error } = await supabase.from('school_textbooks').delete().eq('id', b.id)
    if (error) throw error
  },
}
