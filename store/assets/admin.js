(() => {
  const API = "https://eliteaxis-global-store-api.onrender.com/api/v1";
  let adminKey = "";
  const byId = (id) => document.getElementById(id);
  const authStatus = byId("auth-status");
  const formStatus = byId("form-status");
  const workspace = byId("workspace");
  const setStatus = (node, message, error = false) => {
    node.textContent = message;
    node.style.color = error ? "#ff9b9b" : "";
  };
  async function request(path, options = {}) {
    const response = await fetch(API + path, {
      ...options,
      headers: {
        "Authorization": "Bearer " + adminKey,
        ...(options.body ? {"Content-Type": "application/json"} : {}),
        ...(options.headers || {})
      }
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(body.detail || "Request failed (" + response.status + ")");
    return body;
  }
  async function loadProducts() {
    const button = byId("refresh");
    button.disabled = true;
    try {
      const items = await request("/admin/products");
      const tbody = byId("products");
      tbody.replaceChildren();
      if (!items.length) {
        const row = tbody.insertRow();
        const cell = row.insertCell();
        cell.colSpan = 5;
        cell.textContent = "No products yet. Create your first draft above.";
      }
      for (const item of items) {
        const row = tbody.insertRow();
        [item.title, item.sku, item.division, item.currency + " " + Number(item.price_amount).toFixed(2), item.status].forEach(value => {
          const cell = row.insertCell();
          cell.textContent = String(value ?? "");
        });
      }
      return true;
    } catch (error) {
      setStatus(authStatus, error.message, true);
      if (/credential|admin access/i.test(error.message)) {
        adminKey = "";
        workspace.hidden = true;
      }
      return false;
    } finally {
      button.disabled = false;
    }
  }
  byId("auth-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    adminKey = byId("api-key").value.trim();
    setStatus(authStatus, "Checking access…");
    try {
      const connected = await loadProducts();
      if (!connected) { adminKey = ""; return; }
      workspace.hidden = false;
      byId("api-key").value = "";
      setStatus(authStatus, "Connected. Key remains in page memory only.");
    } catch (error) {
      adminKey = "";
      setStatus(authStatus, error.message, true);
    }
  });
  byId("refresh").addEventListener("click", loadProducts);
  byId("product-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    const form = event.currentTarget;
    const data = Object.fromEntries(new FormData(form).entries());
    data.price_amount = Number(data.price_amount).toFixed(2);
    data.currency = data.currency.toUpperCase();
    setStatus(formStatus, "Creating draft…");
    const submit = form.querySelector('button[type="submit"]');
    submit.disabled = true;
    try {
      await request("/admin/products", {method:"POST", body:JSON.stringify(data)});
      form.reset();
      setStatus(formStatus, "Draft created. It is not visible in the public catalogue.");
      await loadProducts();
    } catch (error) {
      setStatus(formStatus, error.message, true);
    } finally {
      submit.disabled = false;
    }
  });
})();
