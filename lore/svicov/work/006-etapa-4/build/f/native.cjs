// Nativní import lokálního výkresu a snímky v Excalidraw.
const { chromium } = require("playwright");
const fs = require("node:fs");
const path = require("node:path");

(async () => {
  const b = await chromium.launch({ executablePath: "/home/tomt/.local/bin/google-chrome",
    args: ["--no-sandbox"] });
  try {
    const page = await b.newPage({ viewport: { width: 1100, height: 720 } });
    // V headless režimu použij záložní výběr přes HTML input.
    await page.addInitScript(() => { delete window.showOpenFilePicker; });
    await page.goto("https://excalidraw.com/", { waitUntil: "networkidle" });
    await page.locator("canvas").first().waitFor({ state: "visible", timeout: 45000 });
    const [chooser] = await Promise.all([page.waitForEvent("filechooser"),
      page.getByText("Open", {exact: true}).first().click()]);
    await chooser.setFiles(path.join(__dirname, "po.excalidraw"));
    const n = JSON.parse(fs.readFileSync(path.join(__dirname, "po.excalidraw"))).elements.length;
    await page.waitForFunction(count =>
      JSON.parse(localStorage.getItem("excalidraw") || "[]").filter(e => !e.isDeleted).length === count, n);
    console.log("Načteno všech", n, "prvků; první a poslední ID:",
      await page.evaluate(() => JSON.parse(localStorage.getItem("excalidraw")).filter(e => !e.isDeleted)
        .filter((_, i, a) => i === 0 || i === a.length-1).map(e => e.id)));
    console.log("Aplikační stav", await page.evaluate(() => localStorage.getItem("excalidraw-state")));
    for (const [file,x,y] of [["detail-prizemi",440,-730],["detail-patro",7280,520]]) {
      await page.evaluate(([x,y]) => {
        const key = "excalidraw-state";
        const state = JSON.parse(localStorage.getItem(key));
        const zoom = 2.4;
        Object.assign(state, { zoom: {value: zoom}, scrollX: innerWidth/(2*zoom)-x,
          scrollY: innerHeight/(2*zoom)-y });
        localStorage.setItem(key, JSON.stringify(state));
      }, [x,y]);
      await page.reload({waitUntil:"networkidle"});
      await page.locator("canvas").first().waitFor({state:"visible"});
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({path: path.join(__dirname, file + ".png")});
    }
  } finally { await b.close(); }
})().catch(err => { console.error(err); process.exitCode = 1; });
