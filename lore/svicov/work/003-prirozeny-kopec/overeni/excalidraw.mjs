// Opens a plan in the real Excalidraw (excalidraw.com) in a headless Chromium and takes screenshots.
// The plan stays on this machine: only GET requests to excalidraw.com pass, the service worker is bypassed
// and the scene is put into the local storage of a throw-away browser profile.
// Usage: node excalidraw.mjs <chrome binary> <empty profile dir> <outdir> <label> <plan.excalidraw>
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { setTimeout as sleep } from 'node:timers/promises';
import { createHash } from 'node:crypto';

const [bin, profile, outdir, label, file] = process.argv.slice(2);
const W = 1800, Hh = 1800;
mkdirSync(profile, { recursive: true });
const chrome = spawn(bin, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`,
  `--window-size=${W},${Hh}`, '--no-first-run', '--disable-extensions', '--disable-background-networking',
  '--disable-sync', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
const portFile = `${profile}/DevToolsActivePort`;
for (let i = 0; i < 100 && !existsSync(portFile); i++) await sleep(100);
await sleep(300);
const port = readFileSync(portFile, 'utf8').split('\n')[0];
const targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const blocked = new Set(); let passed = 0;
const send = (method, params = {}) => new Promise((res, rej) => {
  pending.set(++id, { res, rej }); ws.send(JSON.stringify({ id, method, params }));
});
ws.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id) { const p = pending.get(m.id); pending.delete(m.id); m.error ? p.rej(new Error(m.error.message)) : p.res(m.result); return; }
  if (m.method === 'Fetch.requestPaused') {
    const { requestId, request } = m.params; const u = new URL(request.url);
    if (request.method === 'GET' && u.hostname === 'excalidraw.com') { passed++; send('Fetch.continueRequest', { requestId }); }
    else { blocked.add(`${request.method} ${u.hostname}`); send('Fetch.failRequest', { requestId, errorReason: 'BlockedByClient' }); }
  }
});
const evaluate = async expression => {
  const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.text);
  return r.result.value;
};
await send('Network.enable'); await send('Network.setBypassServiceWorker', { bypass: true });
await send('Fetch.enable', { patterns: [{ urlPattern: '*' }] });
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: Hh, deviceScaleFactor: 1, mobile: false });

const plan = JSON.parse(readFileSync(file, 'utf8'));
const els = plan.elements.filter(e => !e.isDeleted);
const xs = [], ys = [];
for (const e of els) {
  if (e.points) for (const p of e.points) { xs.push(e.x + p[0]); ys.push(e.y + p[1]); }
  else { xs.push(e.x, e.x + e.width); ys.push(e.y, e.y + e.height); }
}
const bb = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
// views in sketch units (x4 = export): [name, x0, y0, x1, y1]
const views = [['cely', ...bb.map(v => v / 4)], ['kout', -140, -120, 70, 130], ['severni-stena', -110, -390, 270, -170],
  ['sever-list', -240, -465, 200, -250], ['vnitrni-brany', 140, -290, 265, -180], ['zahrada', 100, -210, 240, -35],
  ['prahy-zapad', -125, -170, -25, -70], ['prahy-dvur', 30, -130, 160, -10], ['prahy-vezicka', -60, -260, 30, -190],
  ['brana-cesta', 100, 20, 290, 200], ['vrchol', -10, -100, 100, -20], ['zapadni-banka', -240, -260, -70, 90],
  ['vychod', 200, -330, 435, 60], ['niva', 200, 150, 435, 420], ['most', 50, 235, 230, 405],
  ['pas-nejnize', -155, -202, -115, -162]];
if (label === 'v2') views.push(['nadvori', -60, -255, 135, -20], ['vyrez-knihovny', 440, 100, 860, 400], ['vyrez-veze', 400, -480, 690, 110],
  ['vyrez-zem-knihovna', 640, 270, 860, 350], ['vyrez-zem-vez', 405, -230, 630, -100]);

await send('Page.navigate', { url: 'https://excalidraw.com/' });
await sleep(6000);
const report = { file: file.replace(/^.*\/maps\//, 'maps/'), sha256: createHash('sha256').update(readFileSync(file)).digest('hex'), label, elementsInFile: els.length, views: [] };
const only = (process.env.ONLY || '').split(',').filter(Boolean);       // optional: only these views
for (const [name, x0, y0, x1, y1] of views.filter(v => !only.length || only.includes(v[0]))) {
  const [a, b, c, d] = [x0, y0, x1, y1].map(v => v * 4);
  const pad = name === 'cely' ? 1.12 : 1.02;
  const z = Math.min(W / ((c - a) * pad), Hh / ((d - b) * pad), 10);
  const state = { zoom: { value: z }, scrollX: W / (2 * z) - (a + c) / 2, scrollY: Hh / (2 * z) - (b + d) / 2, theme: 'light', viewBackgroundColor: '#ffffff' };
  await evaluate(`localStorage.setItem('excalidraw', ${JSON.stringify(JSON.stringify(els))});
    localStorage.setItem('excalidraw-state', ${JSON.stringify(JSON.stringify(state))}); localStorage.setItem('excalidraw-theme','light'); true`);
  await send('Page.reload'); await sleep(name === 'cely' ? 7000 : 4500);
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  writeFileSync(`${outdir}/${label}-${name}.png`, Buffer.from(shot.data, 'base64'));
  report.views.push({ name, zoom: +z.toFixed(3), sketch: [x0, y0, x1, y1].map(v => Math.round(v)) });
}
// what Excalidraw itself kept after loading and saving the scene
await sleep(1500);
const kept = JSON.parse(await evaluate(`localStorage.getItem('excalidraw')`));
const byId = new Map(kept.filter(e => !e.isDeleted).map(e => [e.id, e]));
report.elementsKeptByExcalidraw = byId.size;
report.missing = els.filter(e => !byId.has(e.id)).map(e => e.id);
report.changedIndex = els.filter(e => byId.has(e.id) && byId.get(e.id).index !== e.index).length;
report.changedGeometry = els.filter(e => { const k = byId.get(e.id); return k && (Math.abs(k.x - e.x) > 0.01 || Math.abs(k.y - e.y) > 0.01 ||
  JSON.stringify(k.points ?? null) !== JSON.stringify(e.points ?? null) || k.type !== e.type || k.text !== e.text); }).map(e => e.id);
report.textSizes = Object.fromEntries([...byId.values()].filter(e => e.type === 'text').map(e => [e.id, [e.x, e.y, e.width, e.height]]));
report.fonts = await evaluate(`[...document.fonts].filter(f => f.status === 'loaded').map(f => f.family).filter((v,i,a)=>a.indexOf(v)===i)`);
// real width of every text line in the loaded Excalidraw font
const texts = els.filter(e => e.type === 'text').map(e => [e.id, e.text.split('\n'), e.fontSize]);
report.measured = JSON.parse(await evaluate(`document.fonts.ready.then(() => { const c = document.createElement('canvas').getContext('2d');
  return JSON.stringify(Object.fromEntries(${JSON.stringify(texts)}.map(([id, rows, fs]) => { c.font = fs + 'px Excalifont';
    return [id, [Math.max(...rows.map(r => c.measureText(r).width)), rows.length * fs * 1.25]]; }))); })`));
report.userAgent = await evaluate('navigator.userAgent');
report.requestsPassed = passed; report.requestsBlocked = [...blocked];
writeFileSync(`${outdir}/${label}-excalidraw.json`, JSON.stringify(report, null, 1));
console.log(JSON.stringify({ ...report, textSizes: undefined, measured: undefined, views: report.views.length }));
ws.close(); chrome.kill(); process.exit(0);
