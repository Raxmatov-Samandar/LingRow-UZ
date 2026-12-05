// =============================================================================
// PDF text extraction + heuristic Cambridge IELTS parser.
//
// Two layers:
//   1) extractPdfText(file)     — turn a PDF File into per-page plain text.
//   2) parseCambridgeReading()  — best-effort heuristic that takes the text and
//                                 produces a ReadingTest-ish structure (passages
//                                 + questions). It's a starter — Cambridge books
//                                 are messy and the AI parser will eventually
//                                 take over. For now, this gets ~60-80% of a
//                                 test parsed and falls back to raw text for
//                                 anything it can't recognise.
// =============================================================================
import * as pdfjsLib from 'pdfjs-dist'
// Vite-friendly worker import: bundles the worker as a URL.
// eslint-disable-next-line import/no-unresolved
import workerSrc from 'pdfjs-dist/build/pdf.worker.min.mjs?url'

import { isAnswerKeyPage, keyPageHeadings, columnSplitX } from './answerKeyParser'

pdfjsLib.GlobalWorkerOptions.workerSrc = workerSrc as string

// ───────────────────────── extraction ─────────────────────────

export interface PdfPage {
  pageNum: number
  text:    string
}

export interface PdfExtraction {
  numPages: number
  pages:    PdfPage[]
  /** All pages joined with \f form-feed between them. */
  fullText: string
}

export async function extractPdfText(file: File): Promise<PdfExtraction> {
  const buf = await file.arrayBuffer()
  const doc = await pdfjsLib.getDocument({ data: buf }).promise
  const pages: PdfPage[] = []

  for (let i = 1; i <= doc.numPages; i++) {
    const page = await doc.getPage(i)
    const content = await page.getTextContent()
    // pdfjs returns items with str + position; we join with spaces and
    // approximate line breaks via Y-coord changes.
    let lastY: number | null = null
    let text = ''
    for (const item of content.items as Array<{ str: string; transform: number[] }>) {
      const y = item.transform?.[5]
      if (lastY !== null && y !== undefined && Math.abs(y - lastY) > 4) {
        text += '\n'
      }
      text += item.str + ' '
      if (y !== undefined) lastY = y
    }
    pages.push({ pageNum: i, text: text.replace(/[ \t]+/g, ' ').replace(/\n{3,}/g, '\n\n').trim() })
  }

  return {
    numPages: doc.numPages,
    pages,
    fullText: pages.map(p => p.text).join('\n\f\n'),
  }
}

/** True when a PDF has essentially no embedded text layer -- a scanned
 *  photocopy/image book, or a photocopy with just a distributor watermark
 *  on each page (which is what "AFARINESH IELTS House" etc. turn out to
 *  be: a few real words per page, no actual book content). Real Cambridge
 *  text averages several hundred characters per page. */
export function looksScanned(extraction: PdfExtraction): boolean {
  if (extraction.numPages === 0) return false
  const avgCharsPerPage = extraction.fullText.length / extraction.numPages
  return avgCharsPerPage < 120
}

// ───────────────────────── OCR fallback ─────────────────────────
// Scanned PDFs have no text to extract -- extractPdfText() finds nothing to
// find. This renders each page to a canvas and runs Tesseract.js over the
// image instead. Client-side OCR is slow (multiple seconds per page), so
// callers should let the dev restrict it to a page range (e.g. just the
// Reading section) rather than defaulting to the whole book.

export interface OcrProgress {
  page:       number
  totalPages: number
  status:     'rendering' | 'recognizing'
}

export async function ocrPdfPages(
  file: File,
  opts: { fromPage?: number; toPage?: number; onProgress?: (p: OcrProgress) => void } = {}
): Promise<PdfExtraction> {
  const { createWorker } = await import('tesseract.js')
  const buf = await file.arrayBuffer()
  const doc = await pdfjsLib.getDocument({ data: buf }).promise
  const from = Math.max(1, opts.fromPage ?? 1)
  const to = Math.min(doc.numPages, opts.toPage ?? doc.numPages)

  const worker = await createWorker('eng')
  const pages: PdfPage[] = []
  try {
    for (let i = from; i <= to; i++) {
      opts.onProgress?.({ page: i, totalPages: to, status: 'rendering' })
      const page = await doc.getPage(i)
      const viewport = page.getViewport({ scale: 2.2 })
      const canvas = document.createElement('canvas')
      canvas.width = viewport.width
      canvas.height = viewport.height
      const ctx = canvas.getContext('2d')
      if (!ctx) continue
      await page.render({ canvasContext: ctx, viewport, canvas }).promise

      opts.onProgress?.({ page: i, totalPages: to, status: 'recognizing' })
      const { data } = await worker.recognize(canvas)
      let text = data.text.trim()
      // Answer-key pages are two columns; read whole, Tesseract merges them
      // line by line ("1 Ardleigh 21 C"), so read each column on its own.
      if (isAnswerKeyPage(text)) {
        const cols = await recognizeColumns(worker, canvas)
        // headings can straddle the gutter -- keep the whole-page reading of them
        if (cols) text = [cols, ...keyPageHeadings(text)].join('\n')
      }
      pages.push({ pageNum: i, text })
    }
  } finally {
    await worker.terminate()
  }

  return {
    // The book's true page count, not just how many were OCR'd -- a
    // restricted page range shouldn't make the card report a shorter book.
    numPages: doc.numPages,
    pages,
    fullText: pages.map(p => p.text).join('\n\f\n'),
  }
}

/** OCRs the left and right column of a page separately. The split comes
 *  from where the right column's question numbers (21, 22, ...) start in a
 *  word-level OCR of the page; an empty-strip search near the middle is the
 *  fallback when too few numbers were read. */
async function recognizeColumns(
  worker: Awaited<ReturnType<typeof import('tesseract.js')['createWorker']>>,
  canvas: HTMLCanvasElement,
): Promise<string | null> {
  const { width: w, height: h } = canvas
  const { data } = await worker.recognize(canvas, {}, { blocks: true })
  const words = (data.blocks ?? []).flatMap(b => b.paragraphs.flatMap(p => p.lines.flatMap(l => l.words)))
  const split = columnSplitX(words.map(x => ({ text: x.text, x0: x.bbox.x0 })), w) ?? gutterByInk(canvas)
  if (split == null) return null

  const texts: string[] = []
  for (const [x0, x1] of [[0, split], [split, w]]) {
    const col = document.createElement('canvas')
    col.width = x1 - x0
    col.height = h
    col.getContext('2d')?.drawImage(canvas, x0, 0, x1 - x0, h, 0, 0, x1 - x0, h)
    const res = await worker.recognize(col)
    texts.push(res.data.text.trim())
  }
  return texts.join('\n')
}

/** The emptiest vertical strip in the middle of the page. */
function gutterByInk(canvas: HTMLCanvasElement): number | null {
  const ctx = canvas.getContext('2d')
  if (!ctx) return null
  const { width: w, height: h } = canvas
  const px = ctx.getImageData(0, 0, w, h).data
  const lo = Math.floor(w * 0.3)
  const hi = Math.floor(w * 0.7)
  const win = 12
  const ink = new Array<number>(w).fill(0)
  for (let y = Math.floor(h * 0.12); y < Math.floor(h * 0.72); y += 2) {
    for (let x = lo - win; x < hi + win; x++) {
      const k = (y * w + x) * 4
      if (px[k] + px[k + 1] + px[k + 2] < 384) ink[x]++
    }
  }
  let best = Math.floor(w / 2)
  let bestScore = Infinity
  for (let x = lo; x < hi; x++) {
    let sum = 0
    for (let d = -win; d < win; d++) sum += ink[x + d]
    const score = sum * w + Math.abs(x - w / 2)
    if (score < bestScore) { bestScore = score; best = x }
  }
  return best
}

// ───────────────────────── heuristic parser ─────────────────────────
// Lives in cambridgeParser.ts (pdfjs-free, so it can be tested with plain text).
export * from './cambridgeParser'
