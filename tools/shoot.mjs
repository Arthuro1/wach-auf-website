// Headless Chrome screenshots via CDP: node shoot.mjs <url> <outDir> <width> <height> [mobile]
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [, , url, outDir, width, height, mode] = process.argv;
const chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const port = 9400 + Math.floor(Math.random() * 400);
fs.mkdirSync(outDir, { recursive: true });
const userDir = path.resolve(outDir, `profile-${port}`);
const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${userDir}`, '--no-first-run', '--hide-scrollbars', 'about:blank']);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let stderr = '';
proc.stderr.on('data', (d) => { stderr += d; });

async function wsUrl() {
  for (let i = 0; i < 120; i++) {
    const m = stderr.match(/DevTools listening on (ws:\/\/\S+)/);
    if (m) {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      const page = list.find((t) => t.type === 'page');
      if (page) return page.webSocketDebuggerUrl;
    }
    await sleep(250);
  }
  throw new Error('chrome did not start: ' + stderr.slice(0, 500));
}

try {
  const ws = new WebSocket(await wsUrl());
  await new Promise((r) => (ws.onopen = r));
  let id = 0;
  const pending = new Map();
  ws.onmessage = (m) => {
    const d = JSON.parse(m.data);
    if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); }
  };
  const send = (method, params = {}) => new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
  const js = async (expression) => (await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true })).result?.result?.value;

  const W = +width, H = +height, mobile = mode === 'mobile';
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile });
  await send('Page.enable');
  await send('Runtime.enable');
  await send('Page.navigate', { url });
  await sleep(4500);
  await js(`(async () => { document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); await new Promise(r => setTimeout(r, 3500)); return 1; })()`);

  const prefix = mobile ? 'm' : 'd';
  const extra = process.argv[7];
  if (extra) await js(extra);
  if (process.env.FULL) {
    // Ganze Seite in einem Bild: Hero-Höhe festhalten, dann Viewport auf volle Höhe setzen
    await js(`const s = document.createElement('style'); s.textContent = '.hero{min-height:${H}px!important}.cells__map{position:static!important}'; document.head.append(s); 1`);
    const full = await js('document.documentElement.scrollHeight');
    const target = path.join(outDir, process.env.FULL);
    // Chrome zeichnet höchstens 16 384 px am Stück; darüber wiederholt sich im Bild der Seitenanfang.
    // Längere Seiten darum in Streifen aufnehmen und mit ffmpeg zusammensetzen.
    if (full <= 16000) {
      await send('Emulation.setDeviceMetricsOverride', { width: W, height: full, deviceScaleFactor: 1, mobile });
      await sleep(1200);
      const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 80 });
      fs.writeFileSync(target, Buffer.from(r.result.data, 'base64'));
      console.log(JSON.stringify({ full }));
    } else {
      // Wie bei der Aufnahme am Stück: Kopfzeile oben auf der Seite, nichts klebt beim Scrollen fest
      await js(`const t = document.createElement('style'); t.textContent = '.site-header{position:absolute!important}.voices{position:static!important}'; document.head.append(t); 1`);
      const SEG = 4000;
      await send('Emulation.setDeviceMetricsOverride', { width: W, height: SEG, deviceScaleFactor: 1, mobile });
      await sleep(1200);
      const total = await js('document.documentElement.scrollHeight');
      const tmp = fs.mkdtempSync(path.join(outDir, 'streifen-'));
      try {
        const parts = [];
        for (let y = 0; y < total; y += SEG) {
          const want = Math.min(y, total - SEG);
          const top = await js(`window.scrollTo({ top: ${want}, behavior: 'instant' }); window.scrollY`);
          // ffmpeg verschiebt einen zu großen Ausschnitt still – darum hier abbrechen, statt Streifen doppelt zu zeigen
          if (top !== want) throw new Error(`Scrollposition ${top} statt ${want}`);
          await sleep(900);
          const r = await send('Page.captureScreenshot', { format: 'png' });
          const file = path.join(tmp, `${parts.length}.png`);
          fs.writeFileSync(file, Buffer.from(r.result.data, 'base64'));
          parts.push({ file, cropTop: y - top, h: Math.min(SEG, total - y) });
        }
        const after = await js('document.documentElement.scrollHeight');
        if (after !== total) throw new Error(`Seitenhöhe hat sich beim Aufnehmen geändert (${total} → ${after})`);
        const inputs = parts.flatMap((p) => ['-i', p.file]);
        const crops = parts.map((p, i) => `[${i}:v]crop=${W}:${p.h}:0:${p.cropTop}[s${i}]`).join(';');
        const stack = `${parts.map((_, i) => `[s${i}]`).join('')}vstack=inputs=${parts.length}[out]`;
        const ff = spawnSync('ffmpeg', ['-v', 'error', '-y', ...inputs, '-filter_complex', `${crops};${stack}`, '-map', '[out]',
          '-frames:v', '1', '-pix_fmt', 'yuvj420p', '-q:v', '4', target], { encoding: 'utf8' });
        if (ff.error) throw new Error(`ffmpeg nicht gefunden (muss im PATH liegen): ${ff.error.message}`);
        if (ff.status !== 0) throw new Error('ffmpeg: ' + ff.stderr);
        console.log(JSON.stringify({ full: total, stripes: parts.length }));
      } finally {
        fs.rmSync(tmp, { recursive: true, force: true });
      }
    }
    ws.close();
    proc.kill();
    process.exit(0);
  }
  const total = await js('document.documentElement.scrollHeight');
  let n = 0;
  for (let y = 0; y < total; y += H) {
    await js(`window.scrollTo({ top: ${y}, behavior: 'instant' }); 1`);
    await sleep(350);
    const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 82 });
    fs.writeFileSync(path.join(outDir, `${prefix}-${String(n++).padStart(2, '0')}.jpg`), Buffer.from(r.result.data, 'base64'));
  }
  const overflow = await js('document.documentElement.scrollWidth > window.innerWidth');
  console.log(JSON.stringify({ total, segments: n, horizontalOverflow: overflow }));
  ws.close();
} catch (e) {
  console.error(e);
  process.exitCode = 1;
} finally {
  proc.kill();
}
