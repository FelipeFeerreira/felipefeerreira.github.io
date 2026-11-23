// Mede o site (tamanho computado, alvo de toque, contraste, overflow) e grava print em /tmp/opencode/shots.
// Uso: node tools/measure.mjs file://$PWD/index.html antes
// Requer: google-chrome em /usr/bin/google-chrome.
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const CHROME = '/usr/bin/google-chrome';
const PORT = 9333;
const target = process.argv[2] || 'file:///home/emporio-ferreira/orca/site-pessoal/index.html';
const outPrefix = process.argv[3] || 'before';
const outDir = '/tmp/opencode/shots';
fs.mkdirSync(outDir, { recursive: true });

const proc = spawn(CHROME, [
  '--headless=new', `--remote-debugging-port=${PORT}`,
  '--user-data-dir=/tmp/opencode/chrome-prof-' + Date.now(),
  '--no-first-run', '--hide-scrollbars', '--force-device-scale-factor=1',
  '--disable-gpu', 'about:blank'
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function waitPort() {
  for (let i = 0; i < 100; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${PORT}/json/version`);
      if (r.ok) return await r.json();
    } catch {}
    await sleep(150);
  }
  throw new Error('chrome did not start');
}

const ver = await waitPort();
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0;
const pending = new Map();
ws.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
});
const send = (method, params = {}, sessionId) => new Promise(res => {
  const msgId = ++id;
  pending.set(msgId, res);
  ws.send(JSON.stringify({ id: msgId, method, params, ...(sessionId ? { sessionId } : {}) }));
});

const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });

await send('Page.enable', {}, sessionId);
await send('Runtime.enable', {}, sessionId);

const EVAL = `(() => {
  const cs = (el, p) => getComputedStyle(el).getPropertyValue(p).trim();
  const px = v => parseFloat(v) || 0;
  const body = document.body;
  const h1 = document.querySelector('h1');
  const h2 = document.querySelector('h2');
  const hero = document.querySelector('header.hero');
  const top = document.querySelector('.top .wrap');
  const links = [...document.querySelectorAll('a.btn, .lang a, .card .links a, #contato ul a, footer a, a.btn, nav a')];
  const targets = links.map(a => {
    const r = a.getBoundingClientRect();
    return { text: (a.textContent || '').trim().slice(0, 34), w: Math.round(r.width), h: Math.round(r.height) };
  });
  const smallest = targets.slice().sort((a, b) => a.h - b.h)[0] || null;
  // contrast helpers
  const parse = c => {
    const m = c.match(/[\\d.]+/g).map(Number);
    return m.slice(0, 3);
  };
  const lin = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const lum = ([r, g, b]) => 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
  const ratio = (a, b) => { const l1 = lum(a), l2 = lum(b); const hi = Math.max(l1, l2), lo = Math.min(l1, l2); return Math.round(((hi + 0.05) / (lo + 0.05)) * 100) / 100; };
  const bg = parse(cs(body, 'background-color'));
  const samples = ['.headline', '.meta', '.tags li', '.job .when', 'footer', '.lede', '#contato li'].map(sel => {
    const el = document.querySelector(sel);
    if (!el) return null;
    const col = parse(cs(el, 'color'));
    return { sel, size: px(cs(el, 'font-size')), ratioVsBodyBg: ratio(col, bg) };
  }).filter(Boolean);
  // overflow culprits
  const vw = document.documentElement.clientWidth;
  const over = [...document.querySelectorAll('body *')].filter(el => {
    const r = el.getBoundingClientRect();
    return r.right > vw + 0.5;
  }).slice(0, 6).map(el => ({ tag: el.tagName, cls: el.className || '', right: Math.round(el.getBoundingClientRect().right) }));
  return {
    vw, innerWidth: window.innerWidth,
    scrollWidth: document.documentElement.scrollWidth,
    overflow: document.documentElement.scrollWidth - window.innerWidth,
    bodyFont: px(cs(body, 'font-size')),
    bodyLine: cs(body, 'line-height'),
    h1Font: h1 ? px(cs(h1, 'font-size')) : null,
    h1Ratio: h1 ? Math.round((px(cs(h1, 'font-size')) / px(cs(body, 'font-size'))) * 100) / 100 : null,
    h1FontRaw: h1 ? px(cs(h1,'font-size')) : null,
    h2Font: h2 ? px(cs(h2, 'font-size')) : null,
    heroHeight: hero ? Math.round(hero.getBoundingClientRect().height) : null,
    topBar: top ? Math.round(top.getBoundingClientRect().height) : null,
    contentWidth: (() => { const w = document.querySelector('.wrap') || document.querySelector('main') || body; return Math.round(w.getBoundingClientRect().width); })(),
    smallestTarget: smallest,
    targetsBelow44: targets.filter(t => t.h < 44),
    samples, over,
    distinctTextColors: [...new Set([...document.querySelectorAll('body *')].map(el => getComputedStyle(el).color))].slice(0, 8)
  };
})()`;

const report = {};
for (const [label, w, h] of [['390', 390, 844], ['1280', 1280, 900], ['320', 320, 720]]) {
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 700 }, sessionId);
  await send('Page.navigate', { url: target }, sessionId);
  await sleep(900);
  const r = await send('Runtime.evaluate', { expression: EVAL, returnByValue: true }, sessionId);
  report[label] = r.result?.result?.value ?? r.result;
  if (label !== '320') {
    const shot = await send('Page.captureScreenshot', { format: 'png' }, sessionId);
    const name = `${outDir}/${outPrefix}-${label}.png`;
    fs.writeFileSync(name, Buffer.from(shot.result.data, 'base64'));
    report[label].shot = name;
  }
}
console.log(JSON.stringify(report, null, 2));
ws.close();
proc.kill('SIGKILL');
process.exit(0);
