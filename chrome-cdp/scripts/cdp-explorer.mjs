#!/usr/bin/env node
// Explore une page du Chrome pilotable (chrome-cdp.sh) : onglets ouverts, puis éléments cliquables et champs d'une page.
// Usage : node cdp-explorer.mjs [morceau_d_adresse] [--port 9223]
// Sans argument : liste les onglets. Avec un morceau d'adresse : boutons, liens, champs (rôle, aria-label, texte).
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright"); // npm install playwright
const args = process.argv.slice(2);
const i = args.indexOf("--port");
const port = i >= 0 ? args[i + 1] : "9223";
const cible = args.find((a, k) => !a.startsWith("--") && args[k - 1] !== "--port");
const browser = await chromium.connectOverCDP(`http://127.0.0.1:${port}`);
const pages = browser.contexts().flatMap((c) => c.pages());
if (!cible) {
  for (const p of pages) console.log(`${await p.title()}  →  ${p.url()}`);
} else {
  const page = pages.find((p) => p.url().includes(cible));
  if (!page) { console.error(`Aucun onglet ne contient « ${cible} ».`); process.exit(1); }
  const elements = await page.evaluate(() => [...document.querySelectorAll(
    "button, a[href], input, select, textarea, [role=button], [role=tab], [role=menuitem], [role=link]")]
    .filter((e) => e.offsetParent !== null)
    .slice(0, 200)
    .map((e) => ({ balise: e.tagName.toLowerCase(), role: e.getAttribute("role") ?? "", aria: e.getAttribute("aria-label") ?? "",
      type: e.getAttribute("type") ?? "", texte: (e.innerText || e.value || "").trim().slice(0, 60) })));
  for (const e of elements) console.log([e.balise, e.role, e.type, e.aria && `aria="${e.aria}"`, e.texte && `« ${e.texte} »`].filter(Boolean).join("  "));
}
await browser.close(); // se détache seulement : le Chrome reste ouvert
