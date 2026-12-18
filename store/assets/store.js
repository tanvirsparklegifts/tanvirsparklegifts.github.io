const toggle=document.querySelector('.menu-toggle');const nav=document.querySelector('.nav-links');if(toggle&&nav){toggle.addEventListener('click',()=>{const open=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));});nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');}));}

/* Search and per-SKU availability filters for the canonical master catalogue. */
(() => {
  const root = document.getElementById("all-products");
  if (!root) return;
  const search = root.querySelector("#catalogue-search");
  const availability = root.querySelector("#catalogue-availability");
  const output = root.querySelector("#catalogue-results");
  const groups = [...root.querySelectorAll(".catalogue-group")];
  if (!search || !availability || !output || !groups.length) return;

  const applyFilters = () => {
    const query = search.value.trim().toLocaleLowerCase();
    const selected = availability.value;
    let visibleCount = 0;

    groups.forEach((group) => {
      let groupCount = 0;
      group.querySelectorAll("li").forEach((item) => {
        const text = item.textContent.toLocaleLowerCase();
        const itemStatus = item.dataset.availability || group.dataset.availability || "planned";
        const statusMatches = selected === "all" || itemStatus === selected;
        const matches = statusMatches && (!query || text.includes(query));
        item.hidden = !matches;
        if (matches) groupCount += 1;
      });
      group.hidden = groupCount === 0;
      visibleCount += groupCount;
    });

    const statusLabels = {all: "all statuses", available: "available now", development: "in development", planned: "planned"};
    output.textContent = visibleCount
      ? `Showing ${visibleCount} unique SKU entries · ${statusLabels[selected] || selected}.`
      : "No matching products. Try another search or availability filter.";
  };

  search.addEventListener("input", applyFilters);
  availability.addEventListener("change", applyFilters);
  applyFilters();
})();
