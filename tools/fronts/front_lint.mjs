/** Browser geometry and interaction checks for front_lint.py. */
import { existsSync, statSync } from 'node:fs';
import { createRequire } from 'node:module';
import { homedir } from 'node:os';
import path from 'node:path';

const require = createRequire(import.meta.url);
const bundled = path.join(homedir(), '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const systemChrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const executablePath = process.env.FRONT_CHROME || (existsSync(systemChrome) ? systemChrome : undefined);

function inspect() {
  const drawing = document.querySelector('.front-drawing');
  const title = document.querySelector('.front-title');
  if (!drawing || !title) return { findings: ['missing front title or drawing'], links: [] };
  const findings = [];
  const phone = innerWidth <= 600;
  const markSelector = 'a[data-encodes="lesson"], a.hz, .hz.soon, [data-lesson-mark], svg a[href*="aula-"]';
  const encoding = new Set(['lesson', 'anchor', 'route', 'unit', 'exam', 'base', 'legend']);
  const normalize = text => text.normalize('NFC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  const visible = node => {
    if (node.closest('defs, clipPath, mask, marker, pattern, symbol')) return false;
    for (let el = node; el; el = el.parentElement) {
      const css = getComputedStyle(el);
      if (css.visibility !== 'visible' || css.display === 'none' || +css.opacity === 0) return false;
    }
    return true;
  };
  const overlaps = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1
    && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1;
  const outside = (box, frame) => box.left < frame.left - 1 || box.right > frame.right + 1
    || box.top < frame.top - 1 || box.bottom > frame.bottom + 1;
  const rows = [...document.querySelectorAll('.reg-row[href]')];
  const marks = [...drawing.querySelectorAll(markSelector)].filter(visible);
  const frames = [...drawing.querySelectorAll('[data-drawing-frame], svg')].filter(visible);
  const below = [...document.querySelectorAll('.front-exam *, .front-lessons *')]
    .filter(el => !el.childElementCount && visible(el)).map(el => normalize(el.textContent)).filter(Boolean);
  const repeated = text => {
    const label = normalize(text);
    if (label.length < 2) return false;
    if (below.some(line => line === label || (label.includes(' ') && (' ' + line + ' ').includes(' ' + label + ' ')))) return true;
    const exam = label.match(/^(p\d+) aulas? \d+ a \d+$/);
    return exam && below.some(line => line === exam[1] || line.startsWith(exam[1] + ' '));
  };

  const boxes = [];
  for (const region of [title, drawing]) {
    const walker = document.createTreeWalker(region, NodeFilter.SHOW_TEXT);
    for (let node; (node = walker.nextNode());) {
      const el = node.parentElement;
      const text = node.textContent.trim();
      if (!text || el.closest('script, style, title, desc') || !visible(el)) continue;
      const svgText = el.closest('text');
      const range = document.createRange();
      range.selectNodeContents(node);
      const rectangles = svgText ? [range.getBoundingClientRect()] : [...range.getClientRects()];
      const frame = el.closest('[data-drawing-frame], svg');
      const insideMark = el.closest(markSelector);
      const lessonLabel = insideMark || el.closest('[data-encodes="lesson"], .nm, .st, .does');
      for (const box of rectangles.filter(box => box.width && box.height)) {
        boxes.push({ text, box, el, insideMark });
        if (frame && outside(box, frame.getBoundingClientRect())) findings.push(`label crosses frame: ${text}`);
      }
      if (region === drawing && !lessonLabel && repeated(text)) findings.push(`repeats register or exam: ${text}`);
      if (region === drawing && phone && rectangles.some(box => box.width && box.height)) {
        const matrix = svgText?.getScreenCTM();
        const scale = matrix ? Math.hypot(matrix.c, matrix.d) : 1;
        if (parseFloat(getComputedStyle(el).fontSize) * scale < 11 - 0.01) findings.push(`label under 11 px: ${text}`);
      }
    }
  }
  for (const [i, a] of boxes.entries()) {
    for (const b of boxes.slice(i + 1)) {
      if (overlaps(a.box, b.box)) findings.push(`text overlap: ${a.text} / ${b.text}`);
    }
  }

  // A lesson's short name must sit nearer its own mark than any other lesson mark.
  const gap = (box, m) => Math.hypot(Math.max(0, box.left - m.right, m.left - box.right), Math.max(0, box.top - m.bottom, m.top - box.bottom));
  for (const label of drawing.querySelectorAll('.scene-label[data-mark]')) {
    if (!visible(label)) continue;
    const box = label.querySelector('text').getBoundingClientRect();
    const near = marks.map(mark => ({ mark, d: gap(box, mark.querySelector('[data-mark-body]').getBoundingClientRect()) })).sort((p, q) => p.d - q.d)[0];
    if (near && !(near.mark.getAttribute('aria-label') || '').startsWith('Aula ' + label.dataset.mark)) {
      findings.push(`label nearer another lesson mark: ${label.textContent.trim()}`);
    }
  }

  const ornaments = /(?:^|[\s_-])(compass(?:[\s_-]*rose)?|rosa[\s_-]*dos[\s_-]*ventos|cartouche|scale[\s_-]*bar|flourish|inner[\s_-]*frame|frame[\s_-]*within[\s_-]*frame)(?=$|[\s_-])/i;
  const ornamentNames = new Set();
  for (const el of drawing.querySelectorAll('svg *, figure, [data-ornament]')) {
    if (!visible(el)) continue;
    const name = ['id', 'class', 'aria-label', 'data-ornament'].map(attr => el.getAttribute(attr) || '').join(' ');
    const match = name.match(ornaments);
    if (match || el.hasAttribute('data-ornament')) ornamentNames.add(match?.[1]?.toLowerCase() || name.trim() || el.localName);
    if (el.matches('.needle') && el.closest('svg').querySelector('.hub, .rose')) ornamentNames.add('compass rose');
    const isDrawing = el.matches('g, svg > path, svg > line, svg > circle, svg > rect, svg > polyline, svg > polygon, svg > ellipse, svg > use, svg > image, svg > text, svg > a');
    const encodes = el.getAttribute('data-encodes');
    if (isDrawing && (el.localName === 'g' || !el.parentElement.closest('[data-encodes]')) && !encoding.has(encodes)) {
      findings.push(`drawing without valid data-encodes: ${el.localName} ${name.trim() || el.textContent.trim().slice(0, 60) || '(unnamed)'}`);
    }
  }
  for (const name of ornamentNames) findings.push(`ornament: ${name}`);
  for (const frame of frames.filter(el => el.localName === 'svg')) {
    const bounds = frame.getBoundingClientRect();
    const borders = [...frame.querySelectorAll('rect, polygon, path')].filter(el => {
      if (!visible(el)) return false;
      const style = getComputedStyle(el);
      const box = el.getBoundingClientRect();
      const framePath = el.matches('rect, .frame, [data-drawing-frame]') ||
        (style.fill === 'none' && /^[mhlvz0-9.,+\s-]+z$/i.test(el.getAttribute('d') || ''));
      return framePath && style.stroke !== 'none' && box.width >= .7 * bounds.width && box.height >= .7 * bounds.height;
    });
    if (borders.length > 1) findings.push('ornament: frame within a frame');
  }

  const links = [];
  for (const mark of marks) {
    const href = mark.getAttribute('href');
    const markName = mark.getAttribute('aria-label') || mark.getAttribute('data-n') || href;
    const target = (mark.querySelector('.hit, [data-hit]') || mark).getBoundingClientRect();
    const painted = mark.querySelector('[data-mark-body]') || mark.querySelector('.hit.dot') || mark.querySelector('.hit');
    const hit = (painted || mark).getBoundingClientRect();
    if (phone && (target.width < 44 - .01 || target.height < 44 - .01)) findings.push(`tap target under 44 px: ${markName}`);
    for (const label of boxes) {
      const legacyNumber = label.el.closest('.st');
      const ownNumber = legacyNumber?.dataset.n && legacyNumber.dataset.n === mark.dataset.n;
      if (label.insideMark === mark || ownNumber) continue;
      if (overlaps(label.box, hit)) findings.push(`label over lesson mark: ${label.text} / ${markName}`);
    }
    if (mark.localName !== 'a' || !href || mark.getAttribute('tabindex') === '-1') {
      findings.push(`lesson mark has no focusable link: ${markName}`);
      continue;
    }
    const row = rows.find(row => row.getAttribute('href') === href);
    const lessonTitle = row?.querySelector('.reg-t')?.textContent.trim() || mark.dataset.title;
    const goal = row?.querySelector('.reg-does')?.textContent.trim() || mark.dataset.goal;
    mark.dataset.lintIndex = links.length;
    links.push({ href: new URL(href, location.href).href, name: markName, lessonTitle, goal });
  }
  if (!marks.length) findings.push('no lesson marks in hero');
  if (phone && document.documentElement.scrollWidth > innerWidth + 1) findings.push('horizontal overflow');
  if (innerWidth >= 1280 && Math.max(drawing.getBoundingClientRect().bottom, title.getBoundingClientRect().bottom) > innerHeight) {
    findings.push('hero ends below fold');
  }
  for (const selector of ['.front-exam :is(h2,h3)', '.front-lessons :is(.front-section-head,.reg-title,.reg-unit-head,h2)']) {
    const heading = document.querySelector(selector);
    if (!heading || !visible(heading)) continue;
    const { top, bottom } = heading.getBoundingClientRect();
    if (top < innerHeight && bottom > innerHeight) findings.push(`fold cuts heading row: ${heading.textContent.trim()}`);
  }
  return { findings: [...new Set(findings)], links };
}

function captionContains({ lessonTitle, goal }) {
  if (!lessonTitle || !goal) return false;
  const clean = text => text.replace(/\s+/g, ' ').trim().toLowerCase();
  const caption = [...document.querySelectorAll('.front-drawing :is(figcaption,.does)')].filter(el => {
    return el.getBoundingClientRect().width && Number(getComputedStyle(el).opacity) > 0;
  }).map(el => clean(el.textContent)).join(' ');
  return caption.includes(clean(lessonTitle)) && caption.includes(clean(goal));
}

const [root, temp, ...args] = process.argv.slice(2);
const base = 'https://front-lint.local/';
const fileFor = url => path.join(root, decodeURIComponent(new URL(url).pathname));
const isFile = file => statSync(file, { throwIfNoEntry: false })?.isFile();
const separator = args.indexOf('--');
const sizes = args.slice(0, 4).map(size => size.split('x').map(Number));
const themes = args.slice(4, separator);
const slugs = args.slice(separator + 1);
let failed = false;
let browser;
try {
  const { chromium } = require(process.env.FRONT_PLAYWRIGHT || (existsSync(bundled) ? bundled : 'playwright'));
  browser = await chromium.launch({ executablePath, headless: true });
} catch (error) {
  for (const slug of slugs) console.error(`FAIL ${slug}: browser unavailable: ${error.message.split('\n')[0]}`);
  process.exit(1);
}
try {
  for (const slug of slugs) {
    const checked = new Map();
    let courseFailed = false;
    for (const [width, height] of sizes) for (const theme of themes) {
      function fail(message) {
        console.log(`FAIL ${slug} ${width}x${height} ${theme}: ${message.replace(/\s+/g, ' ')}`);
        courseFailed = failed = true;
      }
      const context = await browser.newContext({ viewport: { width, height }, colorScheme: theme, reducedMotion: 'reduce', serviceWorkers: 'block' });
      try {
        await context.addInitScript(value => localStorage.setItem('ordenacoes-theme', value), theme);
        await context.route('**/*', async route => {
          const url = route.request().url();
          const file = url.startsWith(base) && fileFor(url);
          if (file && file.startsWith(root + path.sep) && isFile(file)) await route.fulfill({ path: file });
          else await route.fulfill({ status: 404, body: '' });
        });
        const page = await context.newPage();
        const response = await page.goto(new URL(`courses/${slug}/index.html`, base).href);
        if (!response?.ok()) throw Error(`front HTTP status ${response?.status()}`);
        await page.evaluate(() => document.fonts.ready);
        const { findings, links } = await page.evaluate(inspect);
        await page.screenshot({ path: path.join(temp, `${slug}-${width}-${theme}.png`), animations: 'disabled' });
        findings.forEach(fail);
        for (const [index, lesson] of links.entries()) {
          if (!checked.has(lesson.href)) {
            checked.set(lesson.href, lesson.href.startsWith(new URL(`courses/${slug}/`, base).href)
              && /\.html(?:[#?]|$)/.test(lesson.href) && isFile(fileFor(lesson.href)));
          }
          if (!checked.get(lesson.href)) fail(`lesson page missing: ${lesson.href}`);
          const mark = page.locator(`[data-lint-index="${index}"]`);
          await mark.focus();
          if (!await mark.evaluate(el => el === document.activeElement && el.tabIndex >= 0)) fail(`lesson mark is not focusable: ${lesson.name}`);
          if (!await page.evaluate(captionContains, lesson)) fail(`focus did not show title and goal: ${lesson.name}`);
          await mark.evaluate(el => el.blur());
          try {
            await mark.hover({ timeout: 500 });
            if (!await page.evaluate(captionContains, lesson)) fail(`hover did not show title and goal: ${lesson.name}`);
            await page.mouse.move(0, 0);
          } catch {
            fail(`lesson mark could not be hovered: ${lesson.name}`);
          }
        }
      } catch (error) {
        fail(error.message);
      } finally {
        await context.close();
      }
    }
    if (!courseFailed) console.log(`PASS ${slug}`);
  }
} finally {
  await browser.close();
}
process.exitCode = Number(failed);
