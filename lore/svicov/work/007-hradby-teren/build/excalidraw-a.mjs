// Import a local drawing into the native Excalidraw client and capture its canvas.
import {spawn} from "node:child_process";
import {readFileSync, writeFileSync} from "node:fs";
import {resolve} from "node:path";

const [file, image, profile] = process.argv.slice(2).map(p => resolve(p));
const chrome = spawn(process.env.CHROME || "/opt/google/chrome/chrome", ["--headless", "--no-sandbox", "--disable-gpu",
  "--disable-dev-shm-usage", "--no-first-run", "--remote-debugging-pipe",
  "--user-data-dir=" + profile, "about:blank"], {stdio: ["ignore", "ignore", "ignore", "pipe", "pipe"]});
const pending = new Map();
let id = 0, buf = "";
chrome.stdio[4].setEncoding("utf8").on("data", data => {
  buf += data;
  for (let i; (i = buf.indexOf("\0")) >= 0;) {
    const obj = JSON.parse(buf.slice(0, i));
    buf = buf.slice(i + 1);
    const cb = pending.get(obj.id);
    if (cb) { pending.delete(obj.id); cb(obj); }
  }
});
function send(method, params = {}, sessionId) {
  return new Promise((ok, fail) => {
    const key = ++id;
    pending.set(key, x => x.error ? fail(Error(JSON.stringify(x.error))) : ok(x.result));
    chrome.stdio[3].write(JSON.stringify({id: key, method, params, sessionId}) + "\0");
  });
}
const sleep = ms => new Promise(ok => setTimeout(ok, ms));
const timeout = setTimeout(() => { chrome.kill(); process.exit(1); }, 45000);
try {
  const {targetInfos} = await send("Target.getTargets");
  const {sessionId} = await send("Target.attachToTarget", {targetId: targetInfos.find(t => t.type === "page").targetId, flatten: true});
  const cdp = (method, params) => send(method, params, sessionId);
  const evaluate = async expression => {
    let a = await cdp("Runtime.evaluate", {expression, returnByValue: true, awaitPromise: true});
    if (a.exceptionDetails) throw Error(a.exceptionDetails.text + " " + a.exceptionDetails.exception?.description);
    return a.result.value;
  };
  await cdp("Emulation.setDeviceMetricsOverride", {width: 2080, height: 1900, deviceScaleFactor: 1.5, mobile: false});
  await cdp("Page.navigate", {url: "https://excalidraw.com/"});
  let ready = false;
  for (let i = 0; i < 80 && !ready; i++) {
    await sleep(350);
    ready = await evaluate("Boolean(document.querySelector('.excalidraw canvas'))");
  }
  if (!ready) throw Error(await evaluate("document.body.innerText.slice(0,400)"));
  const drawing = readFileSync(file, "utf8");
  await evaluate(`(() => {
    const target = document.querySelector(".excalidraw canvas.interactive") ??
      document.querySelector(".excalidraw canvas");
    const dataTransfer = new DataTransfer();
    dataTransfer.items.add(new File([${JSON.stringify(drawing)}], "v1-a.excalidraw",
      {type:"application/vnd.excalidraw+json"}));
    target.dispatchEvent(new DragEvent("drop", {bubbles:true, cancelable:true, dataTransfer}));
  })()`);
  const count = await evaluate(`new Promise(resolve => {
    const started = Date.now();
    const timer = setInterval(() => {
      const raw = JSON.parse(localStorage.getItem("excalidraw") ?? "[]");
      if (raw.some(x => x.id === "leg-koruna-t") || Date.now()-started > 6500) {
        clearInterval(timer); resolve(raw.length);
      }
    }, 250);
  })`);
  if (!count) throw Error("No saved Excalidraw elements after import");
  await cdp("Input.dispatchKeyEvent", {type:"keyDown", key:"!", code:"Digit1", text:"!", modifiers:8});
  await cdp("Input.dispatchKeyEvent", {type:"keyUp", key:"!", code:"Digit1", modifiers:8});
  await sleep(500);
  const {data} = await cdp("Page.captureScreenshot", {format: "png"});
  writeFileSync(image, Buffer.from(data, "base64"));
  console.log("Native Excalidraw import:", count, "elements");
} finally {
  clearTimeout(timeout);
  chrome.kill();
}
