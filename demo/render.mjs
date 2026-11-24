import fs from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { createRequire } from 'node:module';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WIDTH = 1920;
const HEIGHT = 1080;
const FPS = 30;

const MODE_CHECK = process.argv.includes('--check');
const MODE_STILLS = process.argv.includes('--stills');

function resolveDepRoot() {
  const local = path.join(__dirname, 'node_modules');
  if (existsSync(path.join(local, 'puppeteer-core'))) return local;
  const fallback = path.join(__dirname, '..', 'promo', 'node_modules');
  if (existsSync(path.join(fallback, 'puppeteer-core'))) return fallback;
  throw new Error(
    '找不到依赖：demo/node_modules 和 ../promo/node_modules 都没有 puppeteer-core。\n' +
    '请在 demo/ 下执行 npm install，或保留 promo/node_modules。'
  );
}

function resolveChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe'
  ].filter(Boolean);
  for (const p of candidates) {
    if (existsSync(p)) return p;
  }
  throw new Error(
    '找不到浏览器。请设置环境变量 CHROME_PATH 指向 chrome.exe 或 msedge.exe。'
  );
}

const depRoot = resolveDepRoot();
const requireFrom = createRequire(path.join(depRoot, 'package.json'));
const puppeteer = requireFrom('puppeteer-core');
const ffmpegPath = requireFrom('ffmpeg-static');

function sha256(buf) {
  return crypto.createHash('sha256').update(buf).digest('hex');
}

async function settle(page, t) {
  await page.evaluate((sec) => window.renderAt(sec), t);
}

async function shotHash(page) {
  const buf = await page.screenshot({ type: 'png' });
  return sha256(buf);
}

async function collectStills(page, stills, stillsDir) {
  const names = stills.map((_, i) => `s${i}.png`);
  for (let i = 0; i < stills.length; i++) {
    await settle(page, stills[i]);
    await page.screenshot({ path: path.join(stillsDir, names[i]), type: 'png' });
    console.log(`  ${names[i]} @ t=${stills[i].toFixed(1)}s`);
  }
  return names;
}

async function checkReport(page) {
  const images = await page.evaluate(async () => {
    const list = Array.from(document.images);
    await Promise.all(list.map((img) => (img.decode ? img.decode().catch(() => {}) : Promise.resolve())));
    return list.map((img) => ({
      src: img.getAttribute('src'),
      complete: img.complete,
      naturalWidth: img.naturalWidth,
      naturalHeight: img.naturalHeight
    }));
  });

  const uniqueImages = [];
  const seen = new Set();
  for (const img of images) {
    if (seen.has(img.src)) continue;
    seen.add(img.src);
    uniqueImages.push(img);
  }

  const viewport = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    scrollHeight: document.documentElement.scrollHeight,
    innerWidth: window.innerWidth,
    innerHeight: window.innerHeight
  }));

  const stills = await page.evaluate(() => window.STILLS.slice());
  const perStill = [];
  const charHits = { claude: [], gemini: [], deepseek: [] };

  for (let i = 0; i < stills.length; i++) {
    await settle(page, stills[i]);
    const metrics = await page.evaluate(() => {
      const textEls = Array.from(document.querySelectorAll('[data-check-text]'));
      const overflows = [];
      const outOfFrame = [];
      for (const el of textEls) {
        if (!el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) continue;
        const rect = el.getBoundingClientRect();
        if (rect.width < 1 || rect.height < 1) continue;
        const id = el.id || el.className || el.tagName;
        if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
          overflows.push({
            id: String(id),
            scrollWidth: el.scrollWidth,
            clientWidth: el.clientWidth,
            scrollHeight: el.scrollHeight,
            clientHeight: el.clientHeight
          });
        }
        if (rect.left < -1 || rect.top < -1 || rect.right > 1921 || rect.bottom > 1081) {
          outOfFrame.push({
            id: String(id),
            left: Math.round(rect.left),
            top: Math.round(rect.top),
            right: Math.round(rect.right),
            bottom: Math.round(rect.bottom)
          });
        }
      }
      const chars = { claude: false, gemini: false, deepseek: false };
      for (const el of document.querySelectorAll('[data-character]')) {
        const who = el.getAttribute('data-character');
        if (!(who in chars)) continue;
        if (!el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) continue;
        const cs = getComputedStyle(el);
        if (Number.parseFloat(cs.opacity) <= 0.8) continue;
        const r = el.getBoundingClientRect();
        const area = Math.max(0, Math.min(r.right, 1920) - Math.max(r.left, 0)) *
          Math.max(0, Math.min(r.bottom, 1080) - Math.max(r.top, 0));
        if (area > 200 * 200) chars[who] = true;
      }
      return { overflows, outOfFrame, chars };
    });
    perStill.push({ name: `s${i}.png`, t: stills[i], overflows: metrics.overflows, outOfFrame: metrics.outOfFrame });
    for (const who of Object.keys(charHits)) {
      if (metrics.chars[who]) charHits[who].push(stills[i]);
    }
  }

  const determinism = [];
  for (const t of [13.0, 48.8]) {
    await settle(page, t);
    const first = await shotHash(page);
    await settle(page, t === 13.0 ? 32.5 : 13.0);
    await settle(page, t);
    const second = await shotHash(page);
    determinism.push({ t, first, second, equal: first === second });
  }

  return {
    viewport,
    images: uniqueImages,
    stills: perStill,
    characters: charHits,
    determinism
  };
}

async function main() {
  const htmlPath = path.join(__dirname, 'index.html');
  const outDir = path.join(__dirname, 'out');
  const stillsDir = path.join(outDir, 'stills');
  const videoPath = path.join(outDir, 'orch-demo.mp4');

  await fs.mkdir(stillsDir, { recursive: true });

  const browser = await puppeteer.launch({
    executablePath: resolveChrome(),
    headless: true,
    defaultViewport: { width: WIDTH, height: HEIGHT, deviceScaleFactor: 1 },
    args: [
      `--window-size=${WIDTH},${HEIGHT}`,
      '--no-sandbox',
      '--disable-setuid-sandbox',
      '--disable-dev-shm-usage',
      '--font-render-hinting=none',
      '--force-color-profile=srgb'
    ]
  });

  const pageErrors = [];
  const consoleErrors = [];
  const requestFailures = [];

  try {
    const page = await browser.newPage();
    page.on('pageerror', (err) => pageErrors.push(String(err && err.message ? err.message : err)));
    page.on('console', (msg) => {
      if (msg.type() === 'error') consoleErrors.push(msg.text());
    });
    page.on('requestfailed', (req) => {
      requestFailures.push(`${req.url()} :: ${req.failure() ? req.failure().errorText : 'unknown'}`);
    });

    await page.setViewport({ width: WIDTH, height: HEIGHT, deviceScaleFactor: 1 });
    await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(async () => {
      await Promise.all(Array.from(document.images).map((img) => (img.decode ? img.decode().catch(() => {}) : Promise.resolve())));
    });

    const duration = await page.evaluate(() => window.DURATION);
    if (typeof duration !== 'number' || duration <= 0) {
      throw new Error(`Invalid window.DURATION: ${duration}`);
    }

    const stills = await page.evaluate(() => window.STILLS.slice());
    if (!Array.isArray(stills) || stills.length !== 9) {
      throw new Error(`window.STILLS 应为 9 个时间点，实际 ${Array.isArray(stills) ? stills.length : typeof stills}`);
    }

    if (MODE_CHECK) {
      const report = await checkReport(page);
      report.errors = {
        pageerror: pageErrors.length,
        consoleError: consoleErrors.length,
        requestFailed: requestFailures.length,
        pageErrors,
        consoleErrors,
        requestFailures
      };
      process.stderr.write('check complete\n');
      process.stdout.write(JSON.stringify(report, null, 2) + '\n');
      return;
    }

    console.log(`Exporting 9 stills to ${stillsDir} ...`);
    await collectStills(page, stills, stillsDir);

    if (MODE_STILLS) {
      console.log('Done (--stills).');
      return;
    }

    const totalFrames = Math.round(duration * FPS);
    console.log(`Rendering ${totalFrames} frames (${duration}s @ ${FPS}fps) to ${videoPath} ...`);

    const ffmpegArgs = [
      '-y',
      '-f', 'image2pipe',
      '-vcodec', 'png',
      '-framerate', String(FPS),
      '-i', '-',
      '-c:v', 'libx264',
      '-pix_fmt', 'yuv420p',
      '-r', String(FPS),
      '-s', `${WIDTH}x${HEIGHT}`,
      '-crf', '18',
      '-movflags', '+faststart',
      '-an',
      videoPath
    ];

    const ffmpeg = spawn(ffmpegPath, ffmpegArgs, { stdio: ['pipe', 'ignore', 'pipe'] });
    let stderrBuf = '';
    ffmpeg.stderr.on('data', (chunk) => {
      stderrBuf += chunk.toString();
    });
    const ffmpegExit = once(ffmpeg, 'close');

    for (let i = 0; i < totalFrames; i++) {
      const t = i / FPS;
      await settle(page, t);
      const buf = await page.screenshot({ type: 'png' });
      if (!ffmpeg.stdin.write(buf)) {
        await once(ffmpeg.stdin, 'drain');
      }
      if ((i + 1) % 150 === 0 || i + 1 === totalFrames) {
        console.log(`  frame ${i + 1}/${totalFrames} (t=${t.toFixed(2)}s)`);
      }
    }

    ffmpeg.stdin.end();
    const [code] = await ffmpegExit;
    if (code !== 0) {
      throw new Error(`ffmpeg exited with code ${code}\n${stderrBuf}`);
    }

    if (pageErrors.length || consoleErrors.length || requestFailures.length) {
      console.error('runtime issues:', { pageErrors, consoleErrors, requestFailures });
    }
    console.log(`Video rendered successfully: ${videoPath}`);
  } finally {
    await browser.close();
  }
}

main().catch((err) => {
  console.error(err && err.stack ? err.stack : err);
  process.exit(1);
});
