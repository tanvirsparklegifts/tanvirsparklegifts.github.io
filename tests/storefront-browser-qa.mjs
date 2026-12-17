import { chromium } from "playwright";
import AxeBuilder from "@axe-core/playwright";
import fs from "node:fs";

const base = process.env.STOREFRONT_URL || "http://127.0.0.1:8000/store/";
const failures = [];
const results = [];
fs.mkdirSync("test-results", { recursive: true });

function check(condition, message) {
  if (!condition) failures.push(message);
  results.push({ check: message, passed: Boolean(condition) });
}

const browser = await chromium.launch({ headless: true });
try {
  const context = await browser.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 1 });
  const page = await context.newPage();
  const consoleErrors = [];
  const pageErrors = [];
  page.on("console", msg => { if (msg.type() === "error") consoleErrors.push(msg.text()); });
  page.on("pageerror", err => pageErrors.push(err.message));

  const response = await page.goto(base, { waitUntil: "networkidle" });
  check(Boolean(response && response.ok()), "Storefront responds successfully");
  await page.locator("h1").first().waitFor({ state: "visible" });
  await page.evaluate(() => document.fonts.ready);

  const desktop = await page.evaluate(() => ({
    title: document.title,
    h1: document.querySelector("h1")?.innerText || "",
    divisions: document.querySelectorAll(".division-grid .division").length,
    collections: document.querySelectorAll(".collection-grid .collection-card").length,
    methodSteps: document.querySelectorAll(".method-flow .method-step").length,
    scrollWidth: document.documentElement.scrollWidth,
    viewportWidth: window.innerWidth,
    legacyCopy: /gift\\s*cards?|NFT|digital collectibles|five divisions/i.test(document.body.innerText),
    brokenImages: [...document.images].filter(img => img.complete && img.naturalWidth === 0).map(img => img.src),
    unresolvedAnchors: [...document.querySelectorAll('a[href^="#"]')]
      .map(a => a.getAttribute("href"))
      .filter(href => href.length > 1 && !document.getElementById(decodeURIComponent(href.slice(1))))
  }));
  check(desktop.h1.includes("Architected to work"), "Architecture-led hero headline is visible");
  check(desktop.divisions === 4, "Exactly four division cards render");
  check(desktop.collections === 4, "Exactly four collection cards render");
  check(desktop.methodSteps === 5, "Five-stage engineering method renders");
  check(desktop.scrollWidth <= desktop.viewportWidth, "Desktop layout has no horizontal overflow");
  check(!desktop.legacyCopy, "Retired Gift Card/NFT/five-division copy is absent");
  check(desktop.brokenImages.length === 0, "All loaded images have valid dimensions");
  check(desktop.unresolvedAnchors.length === 0, "All in-page navigation anchors resolve");
  await page.screenshot({ path: "test-results/storefront-desktop.png", fullPage: true });

  const axeDesktop = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  check(axeDesktop.violations.length === 0, "Desktop accessibility scan has zero WCAG 2.1 A/AA violations");
  if (axeDesktop.violations.length) {
    for (const v of axeDesktop.violations) {
      failures.push(`AXE ${v.id}: ${v.help} (${v.nodes.length} affected nodes)`);
    }
  }

  await page.setViewportSize({ width: 390, height: 844 });
  await page.reload({ waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  const mobile = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    viewportWidth: window.innerWidth,
    h1Visible: (() => { const r = document.querySelector("h1")?.getBoundingClientRect(); return Boolean(r && r.width && r.height); })(),
    divisionCards: document.querySelectorAll(".division-grid .division").length,
    collectionCards: document.querySelectorAll(".collection-grid .collection-card").length
  }));
  check(mobile.scrollWidth <= mobile.viewportWidth, "Mobile layout has no horizontal overflow at 390px");
  check(mobile.h1Visible, "Mobile hero heading remains visible");
  check(mobile.divisionCards === 4 && mobile.collectionCards === 4, "All four divisions and collections remain available on mobile");
  await page.screenshot({ path: "test-results/storefront-mobile.png", fullPage: true });

  await page.locator(".menu-toggle").click();
  check(await page.locator(".nav-links").evaluate(el => el.classList.contains("open")), "Mobile navigation opens from the menu control");
  await page.locator('.nav-links a[href="#architecture-method"]').click();
  check(new URL(page.url()).hash === "#architecture-method", "Mobile method navigation reaches the architecture section");
  check(consoleErrors.length === 0, "No browser console errors");
  check(pageErrors.length === 0, "No uncaught browser JavaScript errors");

  fs.writeFileSync("test-results/qa-summary.json", JSON.stringify({
    base, desktop, mobile,
    axe: { violations: axeDesktop.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.map(n => ({ target: n.target, html: n.html, failureSummary: n.failureSummary })) })) },
    consoleErrors, pageErrors, results, failures
  }, null, 2));

  if (failures.length) {
    console.error("Storefront browser QA failed:\\n" + failures.join("\\n"));
    process.exitCode = 1;
  } else {
    console.log("Storefront browser QA passed:", results.length, "checks");
  }
} finally {
  await browser.close();
}
