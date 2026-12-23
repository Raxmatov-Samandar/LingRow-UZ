var __assign = (this && this.__assign) || function () {
    __assign = Object.assign || function(t) {
        for (var s, i = 1, n = arguments.length; i < n; i++) {
            s = arguments[i];
            for (var p in s) if (Object.prototype.hasOwnProperty.call(s, p))
                t[p] = s[p];
        }
        return t;
    };
    return __assign.apply(this, arguments);
};
var __spreadArray = (this && this.__spreadArray) || function (to, from, pack) {
    if (pack || arguments.length === 2) for (var i = 0, l = from.length, ar; i < l; i++) {
        if (ar || !(i in from)) {
            if (!ar) ar = Array.prototype.slice.call(from, 0, i);
            ar[i] = from[i];
        }
    }
    return to.concat(ar || Array.prototype.slice.call(from));
};
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import path, { dirname, join } from 'node:path';
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';
import seo from './src/data/seo.json';
var LANGS = ['uz', 'ru', 'en'];
var alternates = __spreadArray(__spreadArray([], LANGS.map(function (l) { return [l, seo.levelTest[l].path]; }), true), [['x-default', seo.levelTest.uz.path]], false);
var pages = function () { return __spreadArray(__spreadArray([], Object.entries(seo.home).map(function (_a) {
    var path = _a[0], p = _a[1];
    return (__assign(__assign({}, p), { path: path, canonical: path }));
}), true), LANGS.flatMap(function (lang) {
    var p = seo.levelTest[lang];
    return __spreadArray([
        { path: p.path, lang: lang, title: p.title, description: p.description, image: "/og/daraja-".concat(lang, ".jpg"), canonical: p.path, alternates: alternates }
    ], seo.levels.map(function (level) { return ({ path: "".concat(p.path, "/").concat(level), lang: lang, title: p.shareTitle.replace('{level}', level.toUpperCase()), description: p.shareDescription, image: "/og/daraja-".concat(level, "-").concat(lang, ".jpg") }); }), true);
}), true); };
var esc = function (s) { return s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); };
function render(html, p) {
    var _a;
    var url = seo.site + p.path, tags = __spreadArray(__spreadArray(__spreadArray([
        p.canonical ? "<link rel=\"canonical\" href=\"".concat(seo.site).concat(p.canonical, "\" />") : '<meta name="robots" content="noindex" />'
    ], ((_a = p.alternates) !== null && _a !== void 0 ? _a : []).map(function (_a) {
        var l = _a[0], path = _a[1];
        return "<link rel=\"alternate\" hreflang=\"".concat(l, "\" href=\"").concat(seo.site).concat(path, "\" />");
    }), true), Object.entries({ 'og:type': 'website', 'og:site_name': 'LingRow', 'og:url': url, 'og:title': p.title, 'og:description': p.description, 'og:image': seo.site + p.image, 'og:image:width': '1200', 'og:image:height': '630' })
        .map(function (_a) {
        var k = _a[0], v = _a[1];
        return "<meta property=\"".concat(k, "\" content=\"").concat(esc(v), "\" />");
    }), true), [
        '<meta name="twitter:card" content="summary_large_image" />',
    ], false);
    return html
        .replace(/<html lang="[^"]*"/, "<html lang=\"".concat(p.lang, "\""))
        .replace(/<title>[^<]*<\/title>/, "<title>".concat(esc(p.title), "</title>\n    ").concat(tags.join('\n    ')))
        .replace(/(<meta name="description" content=")[^"]*/, "$1".concat(esc(p.description)));
}
function seoPages() {
    var out = '';
    return {
        name: 'lingrow-seo', apply: 'build',
        configResolved: function (c) { out = join(c.root, c.build.outDir); if (/^([A-Za-z]:)?[\\/]/.test(c.build.outDir))
            out = c.build.outDir; },
        closeBundle: function () {
            var shell = readFileSync(join(out, 'index.html'), 'utf8');
            var write = function (file, text) { mkdirSync(dirname(join(out, file)), { recursive: true }); writeFileSync(join(out, file), text); };
            for (var _i = 0, _a = pages(); _i < _a.length; _i++) {
                var p = _a[_i];
                write(p.path === '/' ? 'index.html' : "".concat(p.path.slice(1), "/index.html"), render(shell, p));
            }
            var urls = __spreadArray(__spreadArray([], seo.sitemap, true), LANGS.map(function (l) { return seo.levelTest[l].path; }), true);
            write('sitemap.xml', "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n".concat(urls.map(function (u) { return "  <url><loc>".concat(seo.site).concat(u, "</loc></url>"); }).join('\n'), "\n</urlset>\n"));
            write('robots.txt', "User-agent: *\nAllow: /\n".concat(seo.private.map(function (p) { return "Disallow: ".concat(p); }).join('\n'), "\n\nSitemap: ").concat(seo.site, "/sitemap.xml\n"));
        },
    };
}
export default defineConfig({
    plugins: [react(), seoPages()],
    resolve: {
        alias: { '@': path.resolve(__dirname, './src') },
    },
    server: { port: 5173, host: true, open: true },
});
