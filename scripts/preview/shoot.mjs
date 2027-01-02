// Screenshots of the built site for the pull request preview (.github/workflows/check-site.yml).
// Usage: node shoot.mjs <site dir> <output dir>. Playwright comes from PW_DIR (its node_modules).
import { existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { createRequire } from 'node:module';
import { extname, join } from 'node:path';

const [site, out] = process.argv.slice(2);
const { chromium } = createRequire(join(process.env.PW_DIR, 'x.js'))('playwright');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
/** Page, file name, and the views it is taken in. */
const PAGES = [
  ['/', 'en', ['desktop-light', 'desktop-dark', 'phone-light', 'phone-dark']],
  ['/cs/', 'cs', ['desktop-light', 'desktop-dark', 'phone-light', 'phone-dark']],
  ['/de/', 'de', ['desktop-light', 'phone-light']],
  ['/sk/', 'sk', ['desktop-light', 'phone-light']],
  ['/pl/', 'pl', ['desktop-light', 'phone-light']],
  ['/cs/soukromi/', 'cs-privacy', ['desktop-light', 'phone-light']],
];
const VIEWS = {
  desktop: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 },
  phone: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
};

mkdirSync(out, { recursive: true });
const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || undefined });
for (const [path, name, views] of PAGES) {
  for (const view of views) {
    const [size, scheme] = view.split('-');
    const context = await browser.newContext({ ...VIEWS[size], colorScheme: scheme, reducedMotion: 'reduce' });
    const page = await context.newPage();
    // The site is served from the folder, as GitHub Pages would (no server needed).
    await page.route('http://site.test/**', (route) => {
      let file = join(site, decodeURIComponent(new URL(route.request().url()).pathname));
      if (existsSync(file) && statSync(file).isDirectory()) file = join(file, 'index.html');
      if (!existsSync(file)) return route.fulfill({ status: 404, body: 'Not found' });
      return route.fulfill({ body: readFileSync(file), contentType: TYPES[extname(file)] ?? 'application/octet-stream' });
    });
    // The pictures must not count as visits (_includes/analytics.html).
    await page.route('https://static.cloudflareinsights.com/**', (route) => route.abort());
    const response = await page.goto(`http://site.test${path}`);
    if (!response || response.status() !== 200) {
      console.log(`${path}: missing`);
      await context.close();
      continue;
    }
    // Scroll down once, so pictures that load lazily are in the full-page shot.
    for (let y = 0; y < 20000; y += 700) {
      await page.evaluate((v) => window.scrollTo(0, v), y);
      await page.waitForTimeout(40);
    }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    await page.screenshot({ path: join(out, `${name}-${view}.png`), fullPage: true });
    await context.close();
  }
}
await browser.close();
