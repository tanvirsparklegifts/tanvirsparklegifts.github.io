(() => {
  "use strict";
  if (document.getElementById("ea-support-launcher")) return;
  const EMAIL = "tanvirsparklegifts909@gmail.com";
  const answers = {
    en: {
      hello: "Hello! I’m the ELITEAXIS Support Assistant. I can guide you through products, checkout, downloads, policies and development services. I’m an automated on-site helper, not a human agent.",
      products: "Previously listed Gumroad items include Crypto Airdrop & Wallet Farming Tracker, Professional Crypto Portfolio Tracker, and the Binance & Bitget Telegram Signal Bot. ELITEAXIS GLOBAL sales are currently paused pending owner release approval; do not treat old listings or prices as a current offer. In Development and Planned products are not purchasable.",
      airdrop: "The Crypto Airdrop & Wallet Farming Tracker is a manual spreadsheet for organising projects, wallet labels, networks, claim windows, vesting and notes. It does not connect wallets, scan chains, verify eligibility or guarantee rewards. Current listing: (Listing link withheld while sales are paused pending release approval.)",
      portfolio: "The Professional Crypto Portfolio Tracker is a manual spreadsheet for recording holdings, cost basis and prices you enter yourself. It calculates estimated value and profit/loss; it does not connect to exchanges or provide live prices, trading, custody or tax advice. Current listing: (Listing link withheld while sales are paused pending release approval.)",
      bot: "The Lightweight Binance & Bitget Telegram Signal Bot is a Python market-monitoring and alert starter. It is designed for public market data and alerts, not automatic orders, withdrawals, balances or custody. Use read-only permissions only if you later configure exchange access. Current listing: (Listing link withheld while sales are paused pending release approval.)",
      checkout: "Purchases are completed on our official Gumroad checkout, not on this website. Open the product’s Gumroad page, review its contents and terms, then complete checkout there. Gumroad handles payment and digital delivery. Never send payment or credentials to anyone by direct message.",
      delivery: "After a successful Gumroad purchase, check the receipt and Gumroad download/access page, and check your email inbox and spam folder. If a file is missing or inaccessible, contact us with the product name and Gumroad order reference. Do not send passwords, one-time codes, private keys or full card details.",
      refund: "For a Gumroad purchase, use the refund/dispute process shown by Gumroad and the policy displayed on the product listing. Our website policy is at https://tanvirsparklegifts.github.io/store/refunds.html. Eligibility depends on the applicable platform terms and law; I cannot approve or issue refunds.",
      services: "We accept project enquiries for custom websites, web apps, landing pages, catalogues, dashboards, Python/FastAPI backends, REST API integrations, secure webhook workflows and business automation. Scope, timeline and fees are agreed in writing before work starts. Email a short brief to " + EMAIL + ".",
      gift: "Gift cards and branded vouchers are a compliance-gated catalogue category. They are not currently offered for purchase. We will list them only after verifying authorised supply, issuer terms and delivery.",
      roadmap: "The All Products catalogue is a roadmap as well as a shop. Items marked In Development, Planned or Compliance-Gated are not purchasable. Only listings clearly marked Available Now should be treated as live products.",
      human: "For a person to review your question, email " + EMAIL + ". Include the product or service name and a short description. For an order issue, include the Gumroad order reference only; never include passwords, payment-card details, API keys, private keys or one-time codes.",
      fallback: "I don’t have a verified answer for that yet. Please email " + EMAIL + " and a person can review your question. Please do not share passwords, one-time codes, API keys, private keys or full payment-card details here."
    },
    bn: {
      hello: "Assalamu alaikum! Ami ELITEAXIS Support Assistant. Product, price, checkout, download, refund policy ebong development service niye guide korte pari. Eta automated website helper—human agent noy.",
      products: "Age Gumroad-e listed item chilo: Crypto Airdrop & Wallet Farming Tracker, Professional Crypto Portfolio Tracker, ebong Binance & Bitget Telegram Signal Bot. ELITEAXIS GLOBAL-er sales owner-er final release approval na howa porjonto paused. Purono listing ba price-ke current offer dhorben na. In Development / Planned item kena jabe na.",
      airdrop: "Airdrop Tracker ekta manual spreadsheet. Project, wallet label, network, claim window, vesting o notes organize korte parben. Eta wallet connect, chain scan ba eligibility verify kore na; reward guarantee-o dey na. Link: (Listing link withheld while sales are paused pending release approval.)",
      portfolio: "Portfolio Tracker-e nijer holdings, cost basis ebong manually price input dite hoy. Eta estimated value o profit/loss calculate kore. Live exchange connection, live price, trading, custody ba tax advice dey na. Link: (Listing link withheld while sales are paused pending release approval.)",
      bot: "Telegram Bot holo Python-based market monitor o alert starter. Eta public market data/alert-er jonno; automatic order, withdrawal, balance access ba custody kore na. Exchange configure korle read-only permission use korben. Link: (Listing link withheld while sales are paused pending release approval.)",
      checkout: "Purchase amader official Gumroad checkout-e complete hoy; ei website-e payment neya hoy na. Product-er Gumroad page open kore details/terms review kore checkout korun. Payment o digital delivery Gumroad handle kore. Kono direct message-e payment ba credential pathaben na.",
      delivery: "Gumroad purchase successful hole receipt, Gumroad download/access page, email inbox ebong spam folder check korun. File na pele product name o Gumroad order reference diye email korun. Password, OTP, private key ba full card details pathaben na.",
      refund: "Gumroad purchase-er refund/dispute process Gumroad ebong product listing-er policy onujayi hobe. Amader policy: https://tanvirsparklegifts.github.io/store/refunds.html. Refund ami approve ba issue korte pari na; platform terms o applicable law projojjo.",
      services: "Amra custom website, web app, landing page, catalogue, dashboard, Python/FastAPI backend, REST API integration, secure webhook o business automation project enquiry nei. Kaj shuru-r age scope, timeline o fee likhito vabe agree hobe. Brief pathan: " + EMAIL,
      gift: "Gift card o branded voucher category ekhono compliance review-er moddhe; ekhon purchase-er jonno available noy. Verified authorised supply o issuer terms confirm holei publish kora hobe.",
      roadmap: "All Products page-e shop-er sathe roadmap-o dekhano hoy. In Development, Planned ba Compliance-Gated mane ekhono buy kora jabe na. Shudhu Available Now mark kora listing live product.",
      human: "Manush diye question review korate " + EMAIL + " e email korun. Product/service name o short description din. Order issue hole shudhu Gumroad order reference din—password, OTP, card details, API key ba private key deben na.",
      fallback: "Ei proshner verified answer amar kache nei. " + EMAIL + " e email korun, team review korte parbe. Ekhane password, OTP, API key, private key ba full card details share korben na."
    }
  };
  const patterns = [
    ["refund", /refund|money back|chargeback|cancel|ফেরত|রিফান্ড|refund kivabe/],
    ["delivery", /download|delivery|deliver|file missing|not received|access|ডাউনলোড|ফাইল|pai nai|download kivabe/],
    ["checkout", /buy|purchase|checkout|payment|pay|কিনব|কিনতে|পেমেন্ট|payment kivabe/],
    ["airdrop", /airdrop|wallet farming|claim tracker|এয়ারড্রপ|airdrop tracker/],
    ["portfolio", /portfolio|holding|profit.?loss|pnl|পোর্টফোলিও/],
    ["bot", /telegram|signal bot|binance|bitget|trading bot|টেলিগ্রাম|বট/],
    ["gift", /gift.?card|voucher|gift card|গিফট কার্ড|voucher/],
    ["services", /custom website|web app|landing page|api integration|webhook|development service|website ban|ওয়েবসাইট|ওয়েবসাইট|ডেভেলপ|service/],
    ["roadmap", /planned|in development|not for sale|available now|roadmap|কবে আসবে|planned product/],
    ["products", /product|price|pricing|কোন product|দাম|price koto|কী কী আছে|ki ki ache/],
    ["human", /human|person|agent|contact|support team|email|মানুষ|যোগাযোগ|কথা bolbo/]
  ];
  const isBangla = s => /[\u0980-\u09FF]/.test(s) || /\b(ami|amar|kivabe|koto|ki|chai|lagbe|korbo|hobe|ache|nai|pabo|kinbo|dam|taka|help|dorkar)\b/i.test(s);
  const launcher = document.createElement("button");
  launcher.id = "ea-support-launcher"; launcher.type = "button"; launcher.setAttribute("aria-expanded", "false");
  launcher.innerHTML = '<span class="ea-support-orb" aria-hidden="true"></span><span id="ea-support-launch-text" class="ea-support-launch-text">Need help?</span>';
  const panel = document.createElement("section");
  panel.id = "ea-support-panel"; panel.className = "ea-support-panel"; panel.hidden = true; panel.setAttribute("role", "dialog"); panel.setAttribute("aria-label", "ELITEAXIS support assistant");
  panel.innerHTML = '<header class="ea-support-head"><div class="ea-support-brand"><span class="ea-support-mark">EA</span><span><strong>ELITEAXIS Support</strong><small>Automated product & service help</small></span></div><button class="ea-support-close" type="button" aria-label="× Close support assistant">×</button></header><div class="ea-support-disclaimer">Automated guidance · No account or payment access</div><div class="ea-support-messages" aria-live="polite" aria-relevant="additions"></div><div class="ea-support-suggestions"><button type="button" data-question="What products and prices are available?">Products & prices</button><button type="button" data-question="How do I buy and download?">Checkout & downloads</button><button type="button" data-question="How do refunds work?">Refund policy</button><button type="button" data-question="I need a custom website or API service">Development services</button></div><form class="ea-support-form"><label class="ea-support-sr" for="ea-support-input">Ask a support question</label><input id="ea-support-input" maxlength="500" autocomplete="off" placeholder="Ask about products or support…" required><button type="submit" aria-label="Send message">Send</button></form><div class="ea-support-foot"><span>Chat stays in this browser session.</span><a href="mailto:' + EMAIL + '?subject=ELITEAXIS%20Support%20Enquiry">Email support ↗</a></div>';
  document.body.append(launcher, panel);
  const messages = panel.querySelector(".ea-support-messages");
  const input = panel.querySelector("#ea-support-input");
  let language = "en";
  function addMessage(text, who) { const node=document.createElement("div"); node.className="ea-support-message "+who; node.textContent=text; messages.appendChild(node); messages.scrollTop=messages.scrollHeight; }
  function answer(text) {
    language = isBangla(text) ? "bn" : "en";
    const lower=text.toLowerCase();
    if (/^(hi|hello|hey|assalamu|salam|হাই|হ্যালো)/i.test(lower.trim())) return answers[language].hello;
    for (const [key, re] of patterns) if (re.test(lower)) return answers[language][key];
    return answers[language].fallback;
  }
  function ask(text) { const clean=text.trim(); if(!clean) return; addMessage(clean,"user"); input.value=""; window.setTimeout(()=>addMessage(answer(clean),"agent"),120); }
  launcher.addEventListener("click",()=>{panel.hidden=false;launcher.setAttribute("aria-expanded","true");launcher.classList.add("is-hidden");input.focus();});
  panel.querySelector(".ea-support-close").addEventListener("click",()=>{panel.hidden=true;launcher.setAttribute("aria-expanded","false");launcher.classList.remove("is-hidden");launcher.focus();});
  panel.querySelector(".ea-support-form").addEventListener("submit",e=>{e.preventDefault();ask(input.value);});
  panel.querySelectorAll("[data-question]").forEach(b=>b.addEventListener("click",()=>ask(b.dataset.question)));
  addMessage(answers.en.hello,"agent");
})();