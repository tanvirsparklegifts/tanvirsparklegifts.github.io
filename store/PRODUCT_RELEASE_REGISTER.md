# ELITEAXIS GLOBAL — Product Release Register

**Updated:** 2026-12-17  
**Operating mode:** Pre-launch; no product may be promoted or sold until its individual release gates pass.  
**Source of truth:** This register records verified platform state and known build evidence. It does not imply every product has been tested or is ready.

## Release status

| SKU | Product | Division | Current verified state | Next required work |
|---|---|---|---|---|
| EA-WEB3-001 | Crypto Airdrop & Wallet Farming Tracker | EA DIGITAL | Gumroad unpublished. Existing buyer attachment is named `crypto_airdrop_tracker.xlsx`, but Gumroad reports file type ZIP (6,612 bytes). V2 workbook was created in the prior build session; current runtime does not contain that generated file for reinspection. | Rebuild/retrieve the V2 workbook in the active build environment; open with a spreadsheet engine; test formulas, dropdowns, date handling, dashboard and print/export; upload final package; re-download and test buyer delivery. |
| EA-FIN-001 | Professional Crypto Portfolio Tracker | EA DIGITAL | Gumroad unpublished. Existing attachment is named `crypto_portfolio_tracker.xlsx`, but Gumroad reports file type ZIP (5,996 bytes). V2 workbook was created in the prior build session; current runtime does not contain that generated file for reinspection. | Rebuild/retrieve V2 workbook; test formulas, allocation, cost basis, P/L, edge cases and recalculation; upload final package; re-download and test buyer delivery. |
| EA-TRD-001 | Binance & Bitget Crypto Telegram Signal Bot | EA DIGITAL | Gumroad unpublished. Eight attachments remain, mixing legacy files and duplicated V2 guides/source. Connector exposes no file-removal operation. V2 Python source passed syntax compilation in prior build session; no live exchange or Telegram test is recorded. | Clean attachment set in Gumroad product editor; verify exact source/requirements/README; run isolated tests and public ticker smoke tests; test Telegram only with a controlled test bot; re-download final ZIP and verify manifest/checksum. |
| EA-API-001 | Python FastAPI REST API Starter Kit | EA DIGITAL | Private repo PR #13 merged; CI passed 24 tests, Ruff, pip-audit, wheel/sdist and Docker health smoke test. Not approved for sale. | Owner review of dependency licences; clean install on supported OS; verify documentation and commercial licence/support terms; prepare final listing and buyer-delivery QA. |
| EA-API-002 | Payment & Webhook Integration Starter Kit | EA DIGITAL | PR #14 merged to private repo main (`041360b12cbec2f644ccdea3d86306887873b8a6`). Feature CI `49894185514` passed 47 tests, Ruff, pip-audit (no known vulnerabilities), wheel/sdist, dependency licence inventory, source archive/checksum, Docker build/health smoke test and artifact upload. Main-branch CI `49894588896` also passed on the merge commit. Production webhook secret requires at least 32 characters; incremental body reader aborts over-limit streams with HTTP 413. Main-branch artifact ZIP 54,473 bytes; digest `3b19b0b8292ae29c883b2380e67c98d29f7590c7bb10b7c400a33f266ec02f8f`; expires 2026-12-30. Sandbox-only scope; merged engineering milestone, not approved for sale. | Owner review of commercial licence/support terms and final price; inspect final archive; clean install on supported OS; verify docs; Gumroad upload/re-download and buyer fulfilment QA. Production authentication/tenant isolation, managed DB, queue/outbox, reconciliation and provider-specific integration are explicitly outside this sandbox product. |
| EA-WEB-001 | Premium Business Website Template Pack | EA DIGITAL | **Active build v0.1.0:** 3 original static templates. Source-level audit passed for landmarks, heading structure, labels, unique IDs, local links/assets and JS syntax; four Node.js behavior tests passed. Contrast tokens adjusted; checked text/button pairs meet WCAG AA thresholds. Static PDF layout review completed; browser/device QA remains pending. QA report included in package. Updated ZIP SHA-256 `bd84b313f96fb7916e988ccf3ab24eebe7fe4bcf631314d510f6b08a4b909bde`. Not uploaded to Gumroad or private repo; not approved for sale. | Cross-browser/device, keyboard/screen-reader and independent accessibility QA; preview media; licence/support approval; Gumroad upload/re-download and buyer-delivery QA. |
| EA-AI-010 | AI Model Evaluation & Prompt Testing Lab | EA AI STUDIO | **Active build v0.1.0 release candidate:** 25 synthetic prompt evaluation cases, weighted rubric JSON, model comparison and prompt experiment CSVs, evaluation protocol, prompt design, reviewer calibration and responsible-use guides. Dedicated CI passed 5 tests for required files, unique 25 cases, CSV structure, rubric weight sum and secret-pattern scan; generated 7,647-byte ZIP, SHA-256 `2a49cd3dc3bda46ad6ea6297cc10f1cf836f34740a58f7f6002e1117d318be86`; artifact ID `17053240139`, digest `b54959f49d374fe09411a1890758d69e9178db26b1934abc42a5b5af06b5be6e` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; editorial evaluation, licence/support, preview media and buyer-delivery QA remain. | Review and sample-run evaluation methodology; verify rubric and test set, safety/privacy; owner licence/support approval; preview media and buyer-delivery QA. |
| EA-AI-001 | AI Prompt & Workflow Toolkit | EA AI STUDIO | **Active build v0.1.0 created (2026-12-17):** 20 original vendor-neutral workflows across 5 categories; JSON and Markdown catalogues, usage/safety guides, licence draft, evaluation scorecard and illustrative SOP example. Five Python package-validation tests passed. ZIP SHA-256 `c4cf104b632ddf92791beea1fdde0cd777fe0a2435873a1cf73d6a0df523f0cf`. Not approved for sale. | Owner/editorial review; sample-run evaluation across AI tools; commercial licence approval; preview media; Gumroad upload/re-download and buyer-delivery QA. |
| EA-CRE-010 | Event Invitation & Celebration Stationery Pack | EA CREATIVE | **Active build v0.1.0 release candidate:** four editable 5:7 proportion SVG layouts (invitation, menu, welcome sign, thank-you card), event brief and guest/RSVP CSV templates, invitation wording, print setup and guest privacy guides. Dedicated CI passed 4 tests for required files, SVG XML/viewBox, CSV structure and secret-pattern scan; generated 6,586-byte ZIP, SHA-256 `b7349167ce69a65eb6b9473421e0bb2eced88d900177ff9fa1a1d04250e232b3`; artifact ID `17052270778`, digest `63fadf4c630a5302fa766c6d2e23c71a085ea70de9addb510864fcb3d5f89c02` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; print/visual, rights/privacy, licence/support and buyer-delivery QA remain. | Verify printer trim/bleed/safe margins; proof all event details; inspect SVG rendering; owner licence/support approval; preview media and buyer-delivery QA. |
| EA-CRE-009 | Original SVG Icon & Infographic Collection | EA CREATIVE | **Active build v0.1.0 release candidate:** 25 original simple outline SVG icon definitions, generated 25 standalone icons and 25-symbol sprite, four editable infographic SVG boards, icon catalogue and style/accessibility/infographic/export guides. Dedicated CI passed 5 tests plus generated icon/sprite/XML checks; packaged 18,963-byte ZIP, SHA-256 `271cedc326872d365886b62ede0b1de1b62ae5993b0ef8ff37ce6030327c68fe`; artifact ID `17051277927`, digest `f85f7b14c8dbe2f1d714c5e05bd2c5621992021448209c2b06187e3a5fd5fe8f` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; visual/accessibility, licence, preview media and buyer-delivery QA remain. | Inspect icon/infographic rendering in browser and vector editor; check contrast/accessibility labels; owner licence/support approval; preview media and buyer-delivery QA. |
| EA-CRE-008 | Printable Planner & Productivity Journal | EA CREATIVE | **Active build v0.1.0 release candidate:** four-page printable PDF generated with ReportLab (monthly calendar, weekly focus, habit tracker, goal review), four editable SVG sources, task/habit/goal CSV trackers and planning/print QA guides. Dedicated CI passed 5 source/template checks, generated and verified 4 PDF pages (7,468 bytes), and packaged a 13,788-byte ZIP; SHA-256 `497ed409507c7dc5305e8181bfaee39b32dd4c09a07b69aea0ca71c8c578e489`; artifact ID `17051750294`, digest `87463a8301a4a1fa66bda9b5e8826f5725a5c8f0bd91831404d348d18745ef37` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; visual/print, licence/support, preview media and buyer-delivery QA remain. | Inspect PDF at print size and real printer margins; visual/editorial review; owner commercial licence/support approval; preview media and buyer-delivery QA. |
| EA-CRE-007 | Resume, CV & Professional Portfolio Design Pack | EA CREATIVE | **Active build v0.1.0 release candidate:** three editable DOCX templates generated by Python (ATS-style CV, modern profile CV and project case study), application tracker/skills inventory/achievement bank CSVs, CV writing, achievement, portfolio and review guides. Dedicated CI passed 4 validation tests, generated and verified three DOCX files (20, 19 and 16 paragraphs), and packaged a 112,368-byte ZIP; SHA-256 `6c30d0195dd7e98b47d3df6c00c52204c6e4b8ecae5e94b80848c2c0546ef15d`; artifact ID `17050407083`, digest `aacd2aa93e7ce3b7e838c386e6204357e3ac4b4c4139687c1c7db60e63a1fe9b` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; Word/LibreOffice visual, privacy/editorial, licence and buyer-delivery QA remain. | Inspect DOCX in Word and LibreOffice; verify ATS reading order and placeholders; approve commercial licence/support; preview media and buyer-delivery QA. |
| EA-CRE-006 | Business Proposal & Pitch Deck Templates | EA CREATIVE | **Active build v0.1.0 release candidate:** 10-slide editable PowerPoint proposal/pitch deck generated by Python, with service scope, project timeline and assumptions/commercial CSV templates, proposal writing, scope control and presentation QA guides. Dedicated CI passed source/template tests, generated and verified 10 slides (44,083-byte PPTX), and packaged a 42,411-byte ZIP; SHA-256 `f9a27cc6008191dc48335a65dffeac6d9170cd2d5bbba57bb1f7e405110e1128`; artifact ID `17049168689`, digest `a106472b7e3ae53a88797aa81c319a9d7cdd228def02c14df786458c299b13a6` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; visual, editorial, legal/commercial terms, licence and buyer-delivery QA remain. | Inspect PPTX in PowerPoint/LibreOffice/Keynote; review commercial/legal template language; approve licence/support; preview media, final archive and buyer-delivery QA. |
| EA-CRE-005 | Interior Moodboard & Material Palette Kit | EA CREATIVE | **Active build v0.1.0 release candidate:** four editable landscape SVG boards (room moodboard, material palette, finish schedule and concept board), room brief/material finish schedule/sample-source CSVs, material palette, room brief and export QA guides. Dedicated CI passed 5 tests for required files, CSV shape, unique schedule IDs, SVG XML/viewBox and secret-pattern scan; generated 7,878-byte ZIP, SHA-256 `303e1d364d6b55d715fbe478ea0c757ac99b0c233a1a03f5990a56588f3b5a5b`; artifact ID `17050835189`, digest `9261cdfb2f95a44bc2939c077a99d7aea803d94b239a020b6b9f3986b58b580a` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; visual, editorial, sourcing, licence and buyer-delivery QA remain. | Inspect exported boards; verify contrast/text and sample imagery; confirm sourcing and rights; owner licence/support approval; preview media and final buyer-delivery QA. |
| EA-CRE-004 | Architecture Portfolio & Project Sheet Pack | EA CREATIVE | **Active build v0.1.0 release candidate:** four editable landscape SVG boards (project title, site analysis, drawing presentation and case study), project brief/drawing index/asset register CSVs, portfolio narrative, board hierarchy and export QA guides. Dedicated CI passed 5 tests for required files, SVG XML/viewBox, CSV rectangularity, drawing IDs and secret-pattern scan; generated 8,411-byte ZIP, SHA-256 `6d3c247f92778f3f3260afde6408dfeb346bffb6cc7bad6e49680e04b54d9377`; artifact ID `17048548519`, digest `a6fdedc40cfa24c5629f29cddfcd2fcfb09c9fee862a9dffa0433c0d085426b7` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; visual, editorial, licence and buyer-delivery QA remain. | Inspect SVG boards in vector editor; verify print/export layout and typography; review confidentiality/attribution and scale warnings; approve commercial licence/support; preview media and buyer-delivery QA. |
| EA-CRE-003 | Social Media Content Calendar & Post Templates | EA CREATIVE | **Active build v0.1.0 release candidate:** 30-day editorial calendar, content brief, campaign planner, asset register and analytics review CSV templates; caption framework/publishing checklist; six original editable 1080×1080 SVG layouts. Dedicated CI passed 5 tests covering 30-row calendar, CSV structure, SVG XML/viewBox and secret-pattern scan; generated 10,038-byte ZIP, SHA-256 `c97b89bb6aea2288e05963ac30fcbac08938bb28a9adf8a561414a21c756c392`; artifact ID `17049811159`, digest `0912acfc430794b48b85f61659a266a648e235cd7f7a6ca132508652e524a91a` (expires 2026-12-30). Not approved for sale; visual, editorial, licensing and buyer-delivery review pending. | Inspect SVG rendering at platform sizes; review copy, accessibility/contrast and platform policy; approve commercial licence/support; create preview media; final archive and buyer-delivery QA. |
| EA-CRE-002 | Premium Brand Identity Presentation Kit | EA CREATIVE | **Active build v0.1.0 release candidate:** 12-slide editable PowerPoint presentation generated from Python source, with brand strategy, logo usage, colour/type and rollout guides, SVG brand board, palette JSON and CSV brief/asset register. Dedicated CI passed source/template checks, generated and verified all 12 slides, and packaged a 49,206-byte ZIP; SHA-256 `86ad482f600fef528f20f1c73b744a56c8b4a44e44a6af13c14d8701e2ed4ef3`; artifact ID `17049996615`, digest `2f5ca5a867b1324a9de7d47de9aa9f10f2a4b1b4c5adcea52fe50c4d7f8e9cc6` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; example wordmark and licence require review. | Visual inspection of generated PowerPoint in PowerPoint/LibreOffice/Keynote; font and trademark/IP review; owner commercial licence/support approval; preview media; final archive and buyer-delivery QA. |
| EA-CRE-001 | Business Branding & Social Media Kit | EA CREATIVE | **Active build v0.1.0 created (2026-12-17):** 12 editable SVG social layouts (6 square, 6 story), brand board, logo placeholder, palette tokens, 12 PNG previews and content templates. Five Python validation tests passed; preview contact sheet and selected full-resolution assets visually reviewed. ZIP SHA-256 `7a779ba00c19d0095f83aebc9ba7dec198f78254b4216035c333b650fa9c381a`. Not approved for sale. | Verify in Figma/Illustrator/Inkscape; platform safe-area/device QA; owner licence approval; Gumroad upload/re-download and buyer-delivery QA. |
| EA-TRD-002 | Advanced Trading Risk & Journal Toolkit | EA DIGITAL | **Active build v0.1.0 created (2026-12-17):** 5-sheet XLSX workbook, fee-aware Long/Short position-size calculator, 200-row journal and dashboard. Six Python tests passed; long/short sample formulas recalculated in LibreOffice with validation OK and estimated stop loss matching the configured risk budget. ZIP SHA-256 `e9aa8942b1f76a77150acc0ca0cf930f8c834165b4ed2454ceaf6c5d7f586b18`. Not approved for sale. | Independent formula/edge-case review; Excel/mobile compatibility; owner licence approval; preview media; Gumroad upload/re-download and buyer-delivery QA. |
| EA-AUTO-001 | Business Automation Toolkit | EA DIGITAL | **Active build v0.1.0 created (2026-12-17):** 8 local CSV/JSON/file utilities, Python CLI, sample data and safety documentation. Nine Python tests passed; sample CLI smoke tests passed for CSV profile/clean/validate, numeric summary, JSON validation, inventory and file-operation dry runs. ZIP SHA-256 `1a9bbf0a1aaeae3d2b759a8efec4d28863e58aa09e7bf33b6d5597e324fa46a3`. Not approved for sale. | Independent code/security review; clean cross-platform install; owner licence approval; preview media; Gumroad upload/re-download and buyer-delivery QA. |
| EA-BIZ-001 | Business Operations & SOP Toolkit | EA DIGITAL | **Active build v0.1.0 release candidate:** ten structured SOPs, implementation/governance guides, KPI dictionary and five editable CSV templates. Dedicated package CI passed structural/content/CSV/security-pattern checks and generated a 15,450-byte ZIP; SHA-256 `b8b6074a3eb68a8b5e2ad130076c0feee367ebaeea206f2088db501a9e5f13a3`; artifact ID `17048063886`, digest `48e511053f39b23f181b1f53f76bbbaec73aeb812cb783b9b3c035b4142196bd` (expires 2026-12-30). Repository-wide CI passed. Not approved for sale; licence is draft. | Editorial/operational review; validate CSVs in Excel, Google Sheets and LibreOffice; final licence/support approval; preview media; final archive and buyer-delivery QA. |
| EA-WEB-002 | E-commerce Website Starter Package | EA DIGITAL | **Active build v0.1.0 release candidate:** responsive static storefront with catalogue, search/category filters, browser-only cart preview and hosted-checkout placeholders. Private PR #15 open. Dedicated product CI and repository-wide CI passed. Chromium, Firefox and WebKit browser QA passed (search, filtering, cart, disabled placeholder checkout, keyboard focus, mobile/desktop overflow); axe-core WCAG 2.1 A/AA automated scan passed with zero violations. Latest CI ZIP 8,470 bytes; SHA-256 `72434b9f238d1381a54c9e4dc036c82e2d41e22cadd3d77c82457dde1d71f0d9`; GitHub artifact ID `17045834479`, uploaded artifact digest `0960e6b2e089a28bff012ce6c41b0c7c51353dec7b296275eb98f51e7abbcae3` (expires 2026-12-30). Not approved for sale. Manual screen-reader review, commercial licence/support, final media, final archive inspection and buyer-delivery QA remain. No payment processing or order persistence. | Firefox/WebKit and full screen-reader QA; owner commercial licence/support approval; product preview media; final archive/clean-use inspection; hosted upload/re-download and buyer-delivery QA. |
| EA-GAME-001 | Interactive Game & Digital Asset Pack | EA GAMES & INTERACTIVE | **Active prototype v0.1.0 created (2026-12-17):** original Neon Memory Grid browser game, 4×4 board, eight pairs, timer/move counter, keyboard-operable cards and responsive UI. Six Node.js game-engine tests passed; HTML structure, local asset and JS syntax checks passed. ZIP SHA-256 `2095d5d244218cf2d41b39164dbf38844b1af55cfe5467181d1f5e4ef60b9f5f`. Not approved for sale. | Cross-browser/device gameplay QA; keyboard/screen-reader review; owner licence approval; preview media; Gumroad upload/re-download and buyer-delivery QA. |


## Initial 50-product portfolio baseline — 2026-12-17

The five division pages now each contain a defined ten-product lineup (50 product definitions total). The canonical SKU, short scope and current state for every item are maintained in [DIVISION_CATALOGUE.md](DIVISION_CATALOGUE.md).

| Division | Defined products | Existing verified packages/prototypes included | Remaining items |
|---|---:|---:|---:|
| EA DIGITAL | 10 | 6 active engineering builds/release candidates plus 3 paused legacy listings | 1 backlog/specification item |
| EA CREATIVE | 10 | 1 active build (EA-CRE-001) | 9 planned items |
| EA AI STUDIO | 10 | 1 active build (EA-AI-001) | 9 planned items |
| EA GAMES & INTERACTIVE | 10 | 1 active prototype (EA-GAME-001) | 9 planned items |
| EA NFT & DIGITAL COLLECTIBLES | 10 | 0 | 10 concepts, all compliance-gated |
| **Total** | **50** | **9 active engineering builds/prototypes + 3 legacy paused listings** | **38 roadmap items, of which 10 are gated concepts** |

**Important distinction:** the 50-product portfolio is a product-definition/catalogue milestone, not 50 completed downloadable packages. Nine active packages/prototypes now have build evidence; the three legacy listings remain unpublished and require rebuild/attachment/delivery QA. All other entries are planned specifications. NFT items cannot accept orders, minting requests or payments before compliance approval.

### Next production sequence
1. Complete and independently QA the existing active packages before any release approval.
2. Build remaining EA DIGITAL products first, then EA CREATIVE and EA AI STUDIO in daily batches.
3. Build playable, tested releases for EA GAMES & INTERACTIVE.
4. Keep NFT concepts in research/design only until legal, IP, platform and payout eligibility is verified.
5. Update this register with actual package paths, versions, test evidence, checksums and buyer-delivery evidence as each product is built.

## Division coverage register

### EA DIGITAL
- Developer kits and APIs: EA-API-001, EA-API-002; further libraries, automation utilities, SaaS foundations and dashboards remain planned.
- Business operations: planner, SOP, automation and KPI/reporting products remain planned.
- Finance and trading: EA-FIN-001, EA-TRD-001 and EA-TRD-002; workbook and bot delivery QA remains open.
- Crypto/Web3: read-only tracking and research utilities; no custody, withdrawal or automated trading capability is implied.
- Education/career, marketing/e-commerce, cybersecurity/data and productivity/knowledge families remain planned.

### EA CREATIVE
- Branding, social media, presentation, resume, planner, printable, illustration, digital art, architecture/3D, photography/mockup and event-template families remain planned until original assets and licences are verified.

### EA AI STUDIO
- Prompt systems, agent/workflow packs, image/video storyboards and creator production kits remain planned until model dependencies, reproducibility limits and rights are documented.

### EA GAMES & INTERACTIVE
- Original games, prototypes, game UI/assets and interactive storytelling remain planned until playable-build and asset-rights QA pass.

### EA NFT & DIGITAL COLLECTIBLES
- Compliance-gated. No minting or sales until IP ownership, platform availability, legal/tax treatment, payout eligibility and customer disclosures are verified.

### ELITEAXIS GLOBAL SERVICES
- Separate service line: websites, web apps, e-commerce catalogues, dashboards, Python/FastAPI backends, REST API integrations, secure webhooks and workflow automation. Each engagement needs a written scope, milestones, acceptance criteria and support boundary.

### Gift cards and vouchers
- Separate compliance-gated collection. No codes or stored-value products until authorised supply, region restrictions, expiry, redemption and fulfilment are verified.


## Five-division catalogue coverage — 2026-12-17

Dedicated division landing pages and the division master map have been added:
- [EA DIGITAL](divisions/ea-digital.html): 5 active builds/release candidates, 3 legacy unpublished products, and EA-WEB-002 priority backlog. Remaining families are explicitly planned.
- [EA CREATIVE](divisions/ea-creative.html): EA-CRE-001 active build; remaining creative families planned.
- [EA AI STUDIO](divisions/ea-ai-studio.html): EA-AI-001 active build; model-specific image/video/agent families planned.
- [EA GAMES & INTERACTIVE](divisions/ea-games-interactive.html): EA-GAME-001 active prototype; remaining game/app/asset families planned.
- [EA NFT & DIGITAL COLLECTIBLES](divisions/ea-nft-digital-collectibles.html): compliance-gated; no product build or sales.

The canonical category-to-SKU map is [DIVISION_CATALOGUE.md](DIVISION_CATALOGUE.md). Division pages describe scope and roadmap; they do not promote planned items to active builds or change any individual product's release state.

### Division completion status

| Division | Structure and page | Current product coverage | Commercial readiness |
|---|---|---|---|
| EA DIGITAL | Catalogue page created | Active builds, legacy paused SKUs and planned families mapped | Not launch-ready; individual product QA/approval pending |
| EA CREATIVE | Catalogue page created | EA-CRE-001 mapped; planned families documented | Not launch-ready |
| EA AI STUDIO | Catalogue page created | EA-AI-001 mapped; planned families documented | Not launch-ready |
| EA GAMES & INTERACTIVE | Catalogue page created | EA-GAME-001 mapped; planned families documented | Not launch-ready |
| EA NFT & DIGITAL COLLECTIBLES | Catalogue page created | Future families mapped | Compliance-gated; unavailable for purchase |

## Store and payment controls
- Website is the catalogue and product-discovery layer.
- Gumroad remains the hosted checkout and digital-delivery provider.
- All three legacy Gumroad listings were verified unpublished on 2026-12-16.
- The public website must not display an item as available unless its matching package and checkout state have been verified.
- No entitlement is granted from an unverified notification; payment must be independently verified with the provider.
- Do not place API secrets, private keys, exchange credentials or customer payment data in public files.
- Etsy remains excluded.
- No production crypto custody, exchange trading, withdrawals or payment processing is enabled by this register.

## Universal release gate
- [ ] Specification, target buyer and supported use cases approved
- [ ] Final deliverables generated and independently opened/tested
- [ ] README, setup guide, version and file manifest included
- [ ] Third-party licences, IP and commercial redistribution rights reviewed
- [ ] Security/privacy and honest limitations reviewed
- [ ] Cover and preview media checked at full resolution
- [ ] Pricing and platform fees reviewed using current evidence
- [ ] Gumroad listing and file order checked
- [ ] Final files re-downloaded from Gumroad and buyer workflow tested
- [ ] Support/refund details and receipt instructions verified
- [ ] Website category, product page, mobile layout and links tested
- [ ] Final release approval recorded

**Launch rule:** No product is to be republished merely because its source code or draft files exist. Each product must independently pass the release gate, and the coordinated store launch remains paused until the agreed divisions and buyer journey are complete.
