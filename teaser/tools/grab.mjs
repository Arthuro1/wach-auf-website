// Captures the exact screens the teaser needs, from the real pages, via headless Chrome (CDP).
// Usage: node tools/grab.mjs <job>   jobs: neu | alt | mobil | all
// Writes PNG/JPEG files to assets/shots/ and measured positions to assets/shots/layout-<job>.json
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..');
const site = path.resolve(root, '../wach-auf-redesign');
const out = path.join(root, 'assets/shots');
fs.mkdirSync(out, { recursive: true });
const chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function browser() {
  const port = 9500 + Math.floor(Math.random() * 300);
  const userDir = path.join(process.env.TEMP || root, `grab-profile-${port}`);
  const proc = spawn(chrome, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${userDir}`,
    '--no-first-run', '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', 'about:blank']);
  let stderr = '';
  proc.stderr.on('data', (d) => { stderr += d; });
  let wsUrl;
  for (let i = 0; i < 120 && !wsUrl; i++) {
    if (/DevTools listening/.test(stderr)) {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      wsUrl = list.find((t) => t.type === 'page')?.webSocketDebuggerUrl;
    }
    if (!wsUrl) await sleep(250);
  }
  if (!wsUrl) throw new Error('chrome did not start: ' + stderr.slice(0, 400));
  const ws = new WebSocket(wsUrl);
  await new Promise((r) => (ws.onopen = r));
  let id = 0;
  const pending = new Map();
  ws.onmessage = (m) => {
    const d = JSON.parse(m.data);
    if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); }
  };
  const send = (method, params = {}) => new Promise((res, rej) => {
    const i = ++id;
    pending.set(i, (d) => (d.error ? rej(new Error(method + ': ' + d.error.message)) : res(d.result)));
    ws.send(JSON.stringify({ id: i, method, params }));
  });
  const js = async (expression) => {
    const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error('JS: ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
    return r.result?.value;
  };
  await send('Page.enable');
  await send('Runtime.enable');
  return {
    send, js,
    async open(url, { width, height, dsf = 1, mobile = false }) {
      await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: dsf, mobile });
      if (mobile) await send('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 5 });
      await send('Page.navigate', { url });
      await sleep(4000);
      // load everything lazy, settle fonts, stop motion
      await js(`(async () => {
        document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
        document.querySelectorAll('img[data-src]').forEach(i => { i.src = i.dataset.src; });
        const H = document.documentElement.scrollHeight;
        for (let y = 0; y < H; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
        window.scrollTo(0, 0);
        await document.fonts.ready;
        await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
        const s = document.createElement('style');
        s.id = 'grab-still';
        s.textContent = '*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}html{scroll-behavior:auto!important}';
        document.head.append(s);
        document.querySelectorAll('video').forEach(v => { v.pause(); });
        return 1;
      })()`);
      await sleep(800);
    },
    async shot(file, clip, { format = 'png', quality = 90, transparent = false } = {}) {
      if (transparent) await send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
      const params = { format, fromSurface: true, captureBeyondViewport: !!clip };
      if (format === 'jpeg') params.quality = quality;
      if (clip) params.clip = { ...clip, scale: 1 };
      const r = await send('Page.captureScreenshot', params);
      if (transparent) await send('Emulation.setDefaultBackgroundColorOverride', {});
      fs.writeFileSync(path.join(out, file), Buffer.from(r.data, 'base64'));
      console.log('wrote', file);
    },
    close() { ws.close(); proc.kill(); },
  };
}

const rectJs = (sel) => `(() => { const e = document.querySelector(${JSON.stringify(sel)}); if (!e) return null;
  const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; })()`;

// ---------- new design, desktop ----------
async function neu() {
  const b = await browser();
  const url = pathToFileURL(path.join(site, 'index.html')).href;
  await b.open(url, { width: 1920, height: 1080, dsf: 1 });
  const L = {};
  const ids = ['top', 'ueber-uns', 'geschichte', 'vision', 'zeugnisse', 'zellen', 'events', 'videos', 'team'];
  for (const id of ids) L[id] = await b.js(rectJs('#' + id));
  // cursor targets in the header (fixed, page coords at scrollY 0)
  L.brand = await b.js(rectJs('.site-header .brand'));
  L.navGeschichte = await b.js(rectJs('.site-nav a[href="#geschichte"]'));
  L.navVideos = await b.js(rectJs('.site-nav a[href="#videos"]'));
  L.chipFulda = await b.js(rectJs('#zellen .chip[data-city=fulda]'));
  L.mapFulda = await b.js(rectJs('.map__city[data-city=fulda] .dot'));
  L.filterStadt = await b.js(rectJs('#videos .chip[data-filter=stadt]'));
  L.tlList = await b.js(rectJs('.timeline__list'));
  L.tlNext = await b.js(rectJs('.timeline__nav button:last-child'));
  L.tlFirst = await b.js(rectJs('.timeline__list .tl'));
  L.historyTitle = await b.js(rectJs('#history-title'));
  L.historyTimeline = await b.js(rectJs('#geschichte ol, #geschichte .history__timeline'));
  L.stories = await b.js(rectJs('#zeugnisse .stories__list, #zeugnisse ul'));
  L.pageH = await b.js('document.documentElement.scrollHeight');

  // header, transparent state at the very top (over the hero) and scrolled state
  await b.js(`document.querySelector('main').style.visibility='hidden'; document.documentElement.style.background='transparent'; document.body.style.background='transparent'; 1`);
  await b.shot('neu-header-top.png', { x: 0, y: 0, width: 1920, height: 76 }, { transparent: true });
  await b.js(`(() => { const h = document.querySelector('.site-header'); h.classList.add('is-scrolled'); h.style.backdropFilter='none'; h.style.background='rgba(13,16,48,0.96)'; return 1; })()`);
  await b.shot('neu-header-scrolled.png', { x: 0, y: 0, width: 1920, height: 76 }, { transparent: true });
  await b.js(`document.querySelector('main').style.visibility=''; document.querySelector('.site-header').style.visibility='hidden'; 1`);

  // hero foreground (overlay gradient, title, lead, buttons, credit) without video and background
  await b.js(`(() => { document.querySelector('.hero__media').style.visibility='hidden'; document.querySelector('.hero').style.background='transparent'; return 1; })()`);
  const hero = L.top;
  await b.shot('neu-hero-fg.png', { x: 0, y: hero.y, width: 1920, height: hero.h }, { transparent: true });
  await b.js(`(() => { document.querySelector('.hero__media').style.visibility=''; document.documentElement.style.background=''; document.body.style.background=''; document.querySelector('.hero').style.background=''; return 1; })()`);

  // section plates (header hidden), 1x; zeugnisse at 2x for the punch-in
  const plates = ['ueber-uns', 'geschichte', 'vision', 'zellen', 'events', 'videos', 'team'];
  for (const id of plates) {
    const r = L[id];
    await b.shot(`neu-${id}.jpg`, { x: 0, y: r.y, width: 1920, height: Math.ceil(r.h) }, { format: 'jpeg', quality: 92 });
  }
  // states the cursor causes
  await b.js(`document.querySelector('#zellen .chip[data-city=fulda]').click(); 1`);
  await sleep(300);
  L.zellenAfter = await b.js(rectJs('#zellen'));
  L.cellPanel = await b.js(rectJs('[data-cell-panel]'));
  await b.shot('neu-zellen-fulda.jpg', { x: 0, y: L.zellenAfter.y, width: 1920, height: Math.ceil(L.zellenAfter.h) }, { format: 'jpeg', quality: 92 });
  await b.js(`document.querySelector('#videos .chip[data-filter=stadt]').click(); 1`);
  await sleep(300);
  L.videosAfter = await b.js(rectJs('#videos'));
  await b.shot('neu-videos-stadt.jpg', { x: 0, y: L.videosAfter.y, width: 1920, height: Math.ceil(L.videosAfter.h) }, { format: 'jpeg', quality: 92 });

  // conference timeline unrolled: same card width, no clipping, transparent ground
  const tl = await b.js(`(() => { const list = document.querySelector('.timeline__list'); const w = list.querySelector('.tl').getBoundingClientRect().width;
    const gap = parseFloat(getComputedStyle(list).columnGap) || 0;
    list.style.overflow='visible'; list.style.gridAutoColumns = w + 'px'; list.style.width = 'max-content'; list.style.maxWidth='none';
    const r = list.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height, card: w, gap }; })()`);
  L.tlStrip = tl;
  await b.shot('neu-timeline-strip.png', { x: tl.x, y: tl.y, width: Math.ceil(tl.w), height: Math.ceil(tl.h) + 4 }, { transparent: true });

  // 2x plate for the reels punch-in
  await b.send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 2, mobile: false });
  await sleep(800);
  const z = await b.js(rectJs('#zeugnisse'));
  await b.shot('neu-zeugnisse@2x.jpg', { x: 0, y: z.y, width: 1920, height: Math.ceil(z.h) }, { format: 'jpeg', quality: 90 });

  fs.writeFileSync(path.join(out, 'layout-neu.json'), JSON.stringify(L, null, 2));
  b.close();
}

// ---------- current live site (only "Über uns" and its facts; never the hero slider) ----------
async function alt() {
  const b = await browser();
  await b.open('https://wach-auf.com/', { width: 1920, height: 1080, dsf: 1 });
  const L = await b.js(`(() => {
    const rect = (e) => { const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; };
    const p = [...document.querySelectorAll('p')].find(e => /Missionsbewegung/.test(e.textContent));
    const about = p.closest('section');
    const statP = [...document.querySelectorAll('p')].find(e => e.textContent.trim() === 'Mitglieder');
    const stats = statP.closest('section');
    const header = document.querySelector('#header');
    return { header: rect(header), about: rect(about), stats: rect(stats), pageH: document.documentElement.scrollHeight };
  })()`);
  // the live site counts its numbers up when they scroll into view: let it finish (90 / 7 / 4)
  await b.js(`window.scrollTo(0, ${Math.round(L.stats.y - 300)}); 1`);
  await sleep(6000);
  const nums = await b.js(`[...document.querySelectorAll('section')].find(s => /Mitglieder/.test(s.textContent)).innerText.replace(/\\s+/g, ' ')`);
  console.log('stats now:', nums);
  await b.js(`window.scrollTo(0, 0); 1`);
  await sleep(500);
  // freeze parallax backgrounds in place so the strip matches what a visitor sees
  await b.js(`(() => { document.querySelectorAll('.parallax-active, [data-parallax]').forEach(e => { e.style.transform='none'; });
    document.querySelectorAll('.bg, .section-bg').forEach(e => { e.style.transform='none'; }); return 1; })()`);
  await b.shot('alt-header.png', { x: 0, y: 0, width: 1920, height: Math.ceil(L.header.h) });
  await b.js(`document.querySelector('#header').style.visibility='hidden'; 1`);
  const y0 = L.about.y, y1 = L.stats.y + L.stats.h + 320;
  await b.shot('alt-ueber-uns.jpg', { x: 0, y: y0, width: 1920, height: Math.ceil(y1 - y0) }, { format: 'jpeg', quality: 92 });
  fs.writeFileSync(path.join(out, 'layout-alt.json'), JSON.stringify(L, null, 2));
  b.close();
}

// ---------- new design, phone: "Mitglied werden" block in DE / FR / EN ----------
async function mobil() {
  const b = await browser();
  const L = {};
  for (const [lang, file] of [['de', 'index.html'], ['fr', 'fr/index.html'], ['en', 'en/index.html']]) {
    await b.open(pathToFileURL(path.join(site, file)).href, { width: 390, height: 844, dsf: 3, mobile: true });
    const y = await b.js(`(() => { const s = document.querySelector('#mitmachen'); return s.getBoundingClientRect().top + scrollY; })()`);
    await b.js(`window.scrollTo(0, ${y} - 76); window.dispatchEvent(new Event('scroll')); 1`);
    await sleep(500);
    L[lang] = {
      langDE: await b.js(`(() => { const r = document.querySelector('.lang-switch [data-lang=de]').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; })()`),
      langFR: await b.js(`(() => { const r = document.querySelector('.lang-switch [data-lang=fr]').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; })()`),
      langEN: await b.js(`(() => { const r = document.querySelector('.lang-switch [data-lang=en]').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; })()`),
      brand: await b.js(`(() => { const r = document.querySelector('.site-header .brand img').getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; })()`),
    };
    await b.shot(`mobil-mitmachen-${lang}.png`);
  }
  fs.writeFileSync(path.join(out, 'layout-mobil.json'), JSON.stringify(L, null, 2));
  b.close();
}

const job = process.argv[2] || 'all';
try {
  if (job === 'neu' || job === 'all') await neu();
  if (job === 'alt' || job === 'all') await alt();
  if (job === 'mobil' || job === 'all') await mobil();
} catch (e) {
  console.error(e);
  process.exitCode = 1;
}
