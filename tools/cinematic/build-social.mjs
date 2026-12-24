// Regenerate the static MCP link previews after changing the bilingual copy.
import { chromium } from 'playwright';
import { readFileSync, mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const root = new URL('../../', import.meta.url);
const previews = JSON.parse(readFileSync(new URL('tools/site-generator/gen/social.json', root)));
const asset = (path, type) => 'data:' + type + ';base64,' + readFileSync(new URL('src/assets/' + path, root)).toString('base64');
const logo = asset('img/brand/pugliai-logo-white-horizontal.svg', 'image/svg+xml');
const font = asset('fonts/geist-latin.woff2', 'font/woff2');
const output = new URL('src/assets/img/social/', root);
mkdirSync(output, { recursive: true });
const browser = await chromium.launch({ channel: process.platform === 'win32' ? 'msedge' : undefined });
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  await page.route('**/*', route => route.abort());
  for (const [slug, [topic, title, caption, heading, ...rows]] of Object.entries(previews)) {
    await page.setContent(`<!doctype html><meta charset="utf-8">
      <style>
        @font-face { font-family: Geist; src: url("${font}") format("woff2"); font-weight: 100 900 }
        * { box-sizing: border-box; margin: 0 }
        body { font: 400 26px Geist; color: #f3f6fc; padding: 56px 64px; height: 630px;
          background: radial-gradient(ellipse at 88% 100%, #284d89 0%, #14273f 36%, #0b121b 76%) }
        header, article, footer, section { display: flex; align-items: center; justify-content: space-between }
        header { padding-bottom: 30px; border-bottom: 1px solid #ffffff42; letter-spacing: -.6px }
        article { height: 382px; gap: 18px }
        h1 { font-weight: 460; font-size: 78px; letter-spacing: -.05em; line-height: 1.04; white-space: nowrap }
        aside { width: 394px; flex-shrink: 0; background: #b5d6ff0e; border: 1px solid #b4d3ff54;
          padding: 26px 30px; border-radius: 22px; box-shadow: inset 0 1px 1px #fff2 }
        h2 { color: #b6d3fa; font-size: 22px; font-weight: 500; padding-bottom: 20px }
        section { height: 63px; border-top: 1px solid #bbccea44; letter-spacing: -.04em; white-space: nowrap }
        strong { font-weight: 520 }
        footer { color: #bcc9da; font-size: 22px; letter-spacing: -.3px }
        i { display: inline-block; width: 10px; height: 10px; background: #a2caff; border-radius: 50%; margin: 0 14px 3px 0 }
      </style>
      <header><img width="180" src="${logo}"><span>${topic}</span></header>
      <article><h1>${title.replace('|', '<br>')}</h1>
        <aside><h2>${heading}</h2>
          ${rows.map(([label, value]) => `<section><span>${label}</span><strong>${value}</strong></section>`).join('')}
        </aside>
      </article>
      <footer><span><i></i>${caption}</span><span>pugliai.com</span></footer>`);
    const ok = await page.evaluate(async () => {
      await document.fonts.ready;
      await document.images[0].decode();
      const h = document.querySelector('h1');
      const fits = () => h.getBoundingClientRect().right + 26 < document.querySelector('aside').getBoundingClientRect().left && document.querySelector('aside').getBoundingClientRect().right <= 1137;
      for (let size = 78; size >= 62 && !fits(); size--) h.style.fontSize = size + 'px';
      return fits() && [...document.querySelectorAll('section')].every(el => el.scrollWidth <= el.clientWidth);
    });
    if (!ok) throw new Error('Preview copy overflows on ' + slug);
    const path = fileURLToPath(new URL(slug.replace('/', '-') + '.png', output));
    await page.screenshot({ path });
  }
} finally {
  await browser.close();
}
