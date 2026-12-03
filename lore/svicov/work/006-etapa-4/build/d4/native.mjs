// Otevře místní soubor v Excalidraw (Ctrl+O) a pořídí výřez.
import {spawn} from "node:child_process";
import {mkdtempSync, readFileSync, rmSync, writeFileSync} from "node:fs";
import {once} from "node:events";
import {fileURLToPath} from "node:url";
const here = fileURLToPath(new URL(".", import.meta.url));
// Krátká cesta je nutná kvůli limitu délky unixového socketu Chromium.
const profile = mkdtempSync("/tmp/excalidraw-008-");
const thePlan = process.argv[3];
const tag = process.argv[4];
const chrome = spawn(process.argv[2], [
  "--headless", "--no-sandbox", "--disable-gpu", "--remote-debugging-pipe",
  "--window-size=2120,1550", "--user-data-dir=" + profile, "about:blank",
], {stdio: ["ignore", "ignore", "inherit", "pipe", "pipe"], env: {...process.env, TMPDIR: profile}});
const pending = new Map();
let number = 0, buf = "", sessionId;
function send(method, params={}, attach=true) {
  const id = ++number;
  return new Promise((resolve, reject) => {
    pending.set(id, {resolve, reject});
    chrome.stdio[3].write(JSON.stringify({id, method, params, sessionId: attach ? sessionId : undefined}) + "\x00");
  });
}
chrome.stdio[4].on("data", bytes => {
  buf += bytes.toString();
  while (buf.includes("\x00")) {
    const end = buf.indexOf("\x00");
    const {id, result, error} = JSON.parse(buf.slice(0, end));
    buf = buf.slice(end + 1);
    if (pending.has(id)) {
      const p = pending.get(id);
      pending.delete(id);
      if (error) p.reject(error); else p.resolve(result);
    }
  }
});
const evalJS = async expression => {
  const {result, exceptionDetails} = await send("Runtime.evaluate", {expression, returnByValue: true});
  if (exceptionDetails) throw Error(exceptionDetails.exception?.description || exceptionDetails.text);
  return result.value;
};
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));
async function until(check) {
  for (let k = 0; k < 100; ++k) {
    const answer = await check();
    if (answer) return answer;
    await pause(150);
  }
  throw Error("Excalidraw neodpověděl");
}
const timeout = setTimeout(() => chrome.kill(), 35000);
try {
  const {targetId} = await send("Target.createTarget", {url: "about:blank"}, false);
  ({sessionId} = await send("Target.attachToTarget", {targetId, flatten: true}, false));
  await send("Page.enable");
  await send("Page.navigate", {url: "https://excalidraw.com/"});
  await until(() => evalJS("!!document.querySelector('.excalidraw canvas')"));
  const data = readFileSync(thePlan, "base64");
  await evalJS(`(() => {
    const bytes = Uint8Array.fromBase64(${JSON.stringify(data)});
    const file = new File([bytes], 'svicov.excalidraw', {type: 'application/vnd.excalidraw+json'});
    window.showOpenFilePicker = async () => [{kind: 'file', name: file.name, getFile: async () => file}];
  })()`);
  for (const type of ["keyDown", "keyUp"]) {
    await send("Input.dispatchKeyEvent", {type, modifiers: 2, key: "o", code: "KeyO", windowsVirtualKeyCode: 79});
  }
  const app = `(() => {
    if (window.nativeApp) return window.nativeApp;
    let div = document.querySelector('.excalidraw canvas');
    let key;
    while (div && !(key = Object.keys(div).find(k => k.startsWith('__reactFiber')))) div = div.parentElement;
    let fiber = div?.[key];
    for (; fiber; fiber = fiber.return) {
      if (typeof fiber.stateNode?.getSceneElements === 'function') return window.nativeApp = fiber.stateNode;
    }
  })()`;
  console.log("Načteno z místního souboru:", await until(() => evalJS(
    "JSON.parse(localStorage.getItem('excalidraw') || '[]').length")));

  const count = await until(() => evalJS(`${app}?.getSceneElements().length`));
  console.log(`Native Excalidraw: ${count} prvků`);
  const expected = JSON.parse(readFileSync(thePlan, "utf8")).elements.length;
  if (count !== expected) throw Error(`Načteno ${count}, čekáno ${expected}`);
  for (const [file, x, y, zoom] of [[`native-${tag}.png`, 9360, 9120, .87]]) {
    await evalJS(`${app}.updateScene({appState: {scrollX: innerWidth / (2 * ${zoom}) - ${x},
      scrollY: innerHeight / (2 * ${zoom}) - ${y}, zoom: {value: ${zoom}}}})`);
    await pause(650);
    const [w, h] = await evalJS("[innerWidth, innerHeight]");
    const width = 2280 * zoom, height = 1480 * zoom;
    const screenshot = await send("Page.captureScreenshot", {format: "png",
      clip: {x: (w - width) / 2, y: (h - height) / 2, width, height, scale: 1}});
    writeFileSync(here + file, Buffer.from(screenshot.data, "base64"));
  }
} finally {
  clearTimeout(timeout);
  if (chrome.exitCode === null && chrome.signalCode === null) {
    const exited = once(chrome, "exit");
    chrome.kill();
    await exited;
  }
  rmSync(profile, {recursive: true, force: true});
}
