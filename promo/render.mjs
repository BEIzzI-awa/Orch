import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import puppeteer from 'puppeteer-core';
import ffmpegPath from 'ffmpeg-static';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const WIDTH = 1920;
const HEIGHT = 1080;
const FPS = 30;
const STILLS = [
  { name: 's1.png', t: 2.5 },
  { name: 's2.png', t: 6.5 },
  { name: 's3.png', t: 12.0 },
  { name: 's4.png', t: 19.5 },
  { name: 's5.png', t: 26.5 },
  { name: 's6.png', t: 30.5 },
  { name: 's7.png', t: 32.5 },
];

const stillsOnly = process.argv.includes('--stills');

async function main() {
  const htmlPath = path.join(__dirname, 'index.html');
  const outDir = path.join(__dirname, 'out');
  const stillsDir = path.join(outDir, 'stills');
  const videoPath = path.join(outDir, 'orch-promo.mp4');

  await fs.mkdir(stillsDir, { recursive: true });

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: true,
    defaultViewport: { width: WIDTH, height: HEIGHT, deviceScaleFactor: 1 },
    args: [
      `--window-size=${WIDTH},${HEIGHT}`,
      '--no-sandbox',
      '--disable-setuid-sandbox',
      '--disable-dev-shm-usage',
      '--font-render-hinting=none',
      '--force-color-profile=srgb',
    ],
  });

  try {
    const page = await browser.newPage();
    await page.setViewport({ width: WIDTH, height: HEIGHT, deviceScaleFactor: 1 });
    await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);

    const duration = await page.evaluate(() => window.DURATION);
    if (typeof duration !== 'number' || duration <= 0) {
      throw new Error(`Invalid window.DURATION: ${duration}`);
    }

    // Export 7 keyframe stills
    console.log('Exporting 7 stills...');
    for (const still of STILLS) {
      await page.evaluate((t) => window.renderAt(t), still.t);
      const outFile = path.join(stillsDir, still.name);
      await page.screenshot({ path: outFile, type: 'png' });
      console.log(`  ${still.name} @ t=${still.t}s`);
    }

    if (stillsOnly) {
      console.log('Done (--stills).');
      return;
    }

    // Render full video by piping PNG frames directly to ffmpeg
    const totalFrames = Math.round(duration * FPS);
    console.log(`Rendering ${totalFrames} frames (${duration}s @ ${FPS}fps) to ${videoPath}...`);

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
      videoPath,
    ];

    const ffmpeg = spawn(ffmpegPath, ffmpegArgs, {
      stdio: ['pipe', 'ignore', 'pipe'],
    });

    let stderrBuf = '';
    ffmpeg.stderr.on('data', (chunk) => {
      stderrBuf += chunk.toString();
    });

    const ffmpegExit = once(ffmpeg, 'close');

    for (let i = 0; i < totalFrames; i++) {
      const t = i / FPS;
      await page.evaluate((sec) => window.renderAt(sec), t);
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

    console.log(`Video rendered successfully: ${videoPath}`);
  } finally {
    await browser.close();
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
