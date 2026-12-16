const toggle=document.querySelector('.menu-toggle');const nav=document.querySelector('.nav-links');if(toggle&&nav){toggle.addEventListener('click',()=>{const open=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));});nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');}));}

/* Search and availability filters for the master product catalogue. */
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
      const statusMatches = selected === "all" || group.dataset.availability === selected;
      let groupCount = 0;
      group.querySelectorAll("li").forEach((item) => {
        const text = item.textContent.toLocaleLowerCase();
        const matches = statusMatches && (!query || text.includes(query));
        item.hidden = !matches;
        if (matches) groupCount += 1;
      });
      group.hidden = groupCount === 0;
      visibleCount += groupCount;
    });

    const statusLabel = selected === "all" ? "all statuses" : selected.replace("-", " ");
    output.textContent = visibleCount
      ? `Showing ${visibleCount} catalogue entries · ${statusLabel}.`
      : "No matching products. Try another search or availability filter.";
  };

  search.addEventListener("input", applyFilters);
  availability.addEventListener("change", applyFilters);
  applyFilters();
})();
