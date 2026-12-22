// =============================================================================
// Loads a page chunk. Every deploy renames the chunks and removes the old ones,
// so a tab opened before a deploy asks for a file that no longer exists. One
// reload fetches the new index.html with the right names. If that does not help
// (no internet, broken deploy) the error goes to PageErrorBoundary.
// =============================================================================
const KEY = 'lr-chunk-reload'
const RETRY_AFTER = 30_000

export function loadPage<T>(load: () => Promise<T>): Promise<T> {
  return load().catch((error: unknown) => {
    try {
      const last = Number(sessionStorage.getItem(KEY) ?? 0)
      if (!navigator.onLine || Date.now() - last < RETRY_AFTER) throw error
      sessionStorage.setItem(KEY, String(Date.now()))
    } catch {
      throw error // also when storage is blocked: without it a reload could loop
    }
    window.location.reload()
    return new Promise<T>(() => {}) // keep the empty fallback until the reload
  })
}
