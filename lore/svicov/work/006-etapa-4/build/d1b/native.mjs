// Otevře místní soubor v Excalidraw (Ctrl+O) a pořídí výřez.
import {spawn} from "node:child_process";
import {mkdirSync, readFileSync, writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
const here = fileURLToPath(new URL(".", import.meta.url));
const profile = here + ".browser";
mkdirSync(profile, {recursive: true});
const chrome = spawn(process.argv[2], [
  "--headless", "--no-sandbox", "--disable-gpu", "--remote-debugging-pipe",
  "--window-size=1620,1120", "--user-data-dir=" + profile, "about:blank",
], {stdio: ["ignore", "ignore", "inherit", "pipe", "pipe"], cwd: here, env: {...process.env, TMPDIR: "/proc/self/cwd/.browser", XDG_CACHE_HOME: profile}});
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
  const data = readFileSync(here + "v4-d1b.excalidraw", "base64");
  await evalJS(`(() => {
    const bytes = Uint8Array.fromBase64(${JSON.stringify(data)});
    const file = new File([bytes], 'v4-d1b.excalidraw', {type: 'application/vnd.excalidraw+json'});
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
  if (count < 5500) throw Error("Neúplně otevřený půdorys");
  const cuts = await evalJS(`${app}.getSceneElements().filter(e => e.id.startsWith('d-')).length`);
  if (cuts < 40) throw Error("Řez D–D v importu chybí");
  console.log(`K6: ${cuts} prvků`);
  for (const [name, cy] of [["rez", 1810], ["staje", 1940]]) {
    await evalJS(`${app}.updateScene({appState: {scrollX: innerWidth / 2 - 2920*4, scrollY: innerHeight / 2 - ${cy}*4, zoom: {value: 1}}})`);
    await pause(600);
    const screenshot = await send("Page.captureScreenshot", {format: "png"});
    writeFileSync(here + "native-" + name + ".png", Buffer.from(screenshot.data, "base64"));
  }
} finally {
  clearTimeout(timeout);
  chrome.kill();
}
