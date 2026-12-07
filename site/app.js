(function() {
  const DATA = window.EXTRASURVIVAL_DATA;
  const LANG_KEY = "extrasurvival_lang";
  let currentLang = localStorage.getItem(LANG_KEY) || (navigator.language || "en").slice(0, 2);
  if (!DATA.ui[currentLang]) currentLang = "en";

  function applyTranslations() {
    const t = DATA.ui[currentLang];
    document.documentElement.lang = currentLang;
    document.querySelectorAll("[data-i18n]").forEach(el => {
      const k = el.getAttribute("data-i18n");
      if (t[k] !== undefined) el.textContent = t[k];
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
      const k = el.getAttribute("data-i18n-placeholder");
      if (t[k] !== undefined) el.setAttribute("placeholder", t[k]);
    });

    // Update pack cards on index
    document.querySelectorAll("[data-pack-desc]").forEach(el => {
      const id = el.getAttribute("data-pack-desc");
      const pk = DATA.packs.find(p => p.id === id);
      if (pk && pk.desc[currentLang]) el.textContent = pk.desc[currentLang];
    });
    // Update texture cards
    document.querySelectorAll("[data-tex-desc]").forEach(el => {
      const name = el.getAttribute("data-tex-desc");
      const tx = DATA.textures.find(x => x.name === name);
      if (tx && tx.desc[currentLang]) el.textContent = tx.desc[currentLang];
    });

    // Update detail page content if present
    const detailRoot = document.getElementById("pack-detail-root");
    if (detailRoot) {
      const id = detailRoot.getAttribute("data-pack-id");
      const pk = DATA.packs.find(p => p.id === id);
      if (pk) {
        const descEl = document.getElementById("detail-desc");
        if (descEl) descEl.textContent = pk.desc[currentLang];
        const featEl = document.getElementById("detail-features");
        if (featEl && pk.features[currentLang]) {
          featEl.innerHTML = pk.features[currentLang].map(f => `<li>${f}</li>`).join("");
        }
      }
      const instEl = document.getElementById("detail-install");
      if (instEl) {
        instEl.innerHTML = t.install_steps.map(s => `<li>${s}</li>`).join("");
      }
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    const sel = document.getElementById("lang-select");
    if (sel) {
      sel.value = currentLang;
      sel.addEventListener("change", () => {
        currentLang = sel.value;
        localStorage.setItem(LANG_KEY, currentLang);
        applyTranslations();
      });
    }

    // Search & filter on home page
    const search = document.getElementById("pack-search");
    const pills = document.querySelectorAll(".pill");
    let activeCat = "all";

    function filterCards() {
      const q = (search ? search.value : "").toLowerCase().trim();
      document.querySelectorAll(".pack-card").forEach(card => {
        const cat = card.getAttribute("data-cat");
        const txt = card.textContent.toLowerCase();
        const ok = (activeCat === "all" || cat === activeCat) && (!q || txt.includes(q));
        card.style.display = ok ? "flex" : "none";
      });
    }

    pills.forEach(p => p.addEventListener("click", () => {
      pills.forEach(x => x.classList.remove("active"));
      p.classList.add("active");
      activeCat = p.getAttribute("data-filter");
      filterCards();
    }));
    if (search) search.addEventListener("input", filterCards);

    applyTranslations();
  });
})();
