import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import path, { dirname, join } from 'node:path';
import react from '@vitejs/plugin-react';
import { defineConfig, type Plugin } from 'vite';
import seo from './src/data/seo.json';

// ── Qidiruv va havola ko'rinishi ─────────────────────────────────────────────
// Build oxirida ochiq sahifalar uchun o'z sarlavhasi, tavsifi va rasmi bor HTML yoziladi (Telegram va Facebook sahifa
// kodini ishga tushirmaydi), sitemap.xml va robots.txt ham. Matnlar: src/data/seo.json.
interface Page { path: string; lang: string; title: string; description: string; image: string; canonical?: string; alternates?: [string, string][] }
const LANGS = ['uz', 'ru', 'en'] as const
const alternates: [string, string][] = [...LANGS.map((l): [string, string] => [l, seo.levelTest[l].path]), ['x-default', seo.levelTest.uz.path]]

const pages = (): Page[] => [
  ...Object.entries(seo.home).map(([path, p]) => ({ ...p, path, canonical: path })),
  ...LANGS.flatMap((lang): Page[] => {
    const p = seo.levelTest[lang]
    return [
      { path: p.path, lang, title: p.title, description: p.description, image: `/og/daraja-${lang}.jpg`, canonical: p.path, alternates },
      // Ulashilgan natija. Bunga canonical qo'yilmaydi: Telegram o'sha manzilga o'tib, umumiy rasmni ko'rsatadi. Qidiruvga noindex.
      ...seo.levels.map(level => ({ path: `${p.path}/${level}`, lang, title: p.shareTitle.replace('{level}', level.toUpperCase()), description: p.shareDescription, image: `/og/daraja-${level}-${lang}.jpg` })),
    ]
  }),
]

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;')
function render(html: string, p: Page): string {
  const url = seo.site + p.path, tags = [
    p.canonical ? `<link rel="canonical" href="${seo.site}${p.canonical}" />` : '<meta name="robots" content="noindex" />',
    ...(p.alternates ?? []).map(([l, path]) => `<link rel="alternate" hreflang="${l}" href="${seo.site}${path}" />`),
    ...Object.entries({ 'og:type': 'website', 'og:site_name': 'LingRow', 'og:url': url, 'og:title': p.title, 'og:description': p.description, 'og:image': seo.site + p.image, 'og:image:width': '1200', 'og:image:height': '630' })
      .map(([k, v]) => `<meta property="${k}" content="${esc(v)}" />`),
    '<meta name="twitter:card" content="summary_large_image" />',
  ]
  return html
    .replace(/<html lang="[^"]*"/, `<html lang="${p.lang}"`)
    .replace(/<title>[^<]*<\/title>/, `<title>${esc(p.title)}</title>\n    ${tags.join('\n    ')}`)
    .replace(/(<meta name="description" content=")[^"]*/, `$1${esc(p.description)}`)
}

function seoPages(): Plugin {
  let out = ''
  return {
    name: 'lingrow-seo', apply: 'build',
    configResolved(c) { out = join(c.root, c.build.outDir); if (/^([A-Za-z]:)?[\\/]/.test(c.build.outDir)) out = c.build.outDir },
    closeBundle() {
      const shell = readFileSync(join(out, 'index.html'), 'utf8')
      const write = (file: string, text: string) => { mkdirSync(dirname(join(out, file)), { recursive: true }); writeFileSync(join(out, file), text) }
      for (const p of pages()) write(p.path === '/' ? 'index.html' : `${p.path.slice(1)}/index.html`, render(shell, p))
      const urls = [...seo.sitemap, ...LANGS.map(l => seo.levelTest[l].path)]
      write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map(u => `  <url><loc>${seo.site}${u}</loc></url>`).join('\n')}\n</urlset>\n`)
      write('robots.txt', `User-agent: *\nAllow: /\n${seo.private.map(p => `Disallow: ${p}`).join('\n')}\n\nSitemap: ${seo.site}/sitemap.xml\n`)
    },
  }
}

export default defineConfig({
  plugins: [react(), seoPages()],
  resolve: {
    alias: { '@': path.resolve(__dirname, './src') },
  },
  server: { port: 5173, host: true, open: true },
});
