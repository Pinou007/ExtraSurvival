(function() {
  const DATA = window.EXTRASURVIVAL_DATA;
  const LANG_KEY = "extrasurvival_lang_pref";
  const THEME_KEY = "extrasurvival_theme_pref";

  function norm(s) {
    return (s || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/œ/g, "oe")
      .replace(/æ/g, "ae")
      .trim();
  }

  function resolveLang(pref) {
    if (pref && pref !== "auto" && DATA.ui[pref]) return pref;
    const langs = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || "en"];
    for (const l of langs) {
      const code = String(l).slice(0, 2).toLowerCase();
      if (DATA.ui[code]) return code;
    }
    return "en";
  }

  function resolveTheme(pref) {
    if (pref === "light" || pref === "dark") return pref;
    return (window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches) ? "light" : "dark";
  }

  let langPref = localStorage.getItem(LANG_KEY) || "auto";
  let themePref = localStorage.getItem(THEME_KEY) || "system";
  let currentLang = resolveLang(langPref);

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", resolveTheme(themePref));
  }
  applyTheme();

  if (window.matchMedia) {
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => {
      if (themePref === "system") applyTheme();
    });
  }

  function applyTranslations() {
    currentLang = resolveLang(langPref);
    const t = DATA.ui[currentLang] || DATA.ui.en;
    document.documentElement.lang = currentLang;

    document.querySelectorAll("[data-i18n]").forEach(el => {
      const k = el.getAttribute("data-i18n");
      if (t[k] !== undefined) el.textContent = t[k];
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
      const k = el.getAttribute("data-i18n-placeholder");
      if (t[k] !== undefined) el.setAttribute("placeholder", t[k]);
    });

    document.querySelectorAll("[data-item-desc]").forEach(el => {
      const id = el.getAttribute("data-item-desc");
      const item = DATA.catalog.find(x => x.id === id);
      if (item && item.desc[currentLang]) el.textContent = item.desc[currentLang];
    });

    const detailRoot = document.getElementById("pack-detail-root");
    if (detailRoot) {
      const id = detailRoot.getAttribute("data-pack-id");
      const kind = detailRoot.getAttribute("data-pack-kind");
      const pk = DATA.packs.find(p => p.id === id) || DATA.textures.find(x => x.id === id);
      if (pk) {
        const descEl = document.getElementById("detail-desc");
        if (descEl) descEl.textContent = pk.desc[currentLang];
        const featEl = document.getElementById("detail-features");
        if (featEl && pk.features && pk.features[currentLang]) {
          featEl.innerHTML = pk.features[currentLang].map(f => "<li>" + f + "</li>").join("");
        }
      }
      const instEl = document.getElementById("detail-install");
      if (instEl) {
        const steps = kind === "texture" ? t.tex_install_steps : t.install_steps;
        instEl.innerHTML = steps.map(s => "<li>" + s + "</li>").join("");
      }
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    const langSel = document.getElementById("lang-select");
    if (langSel) {
      langSel.value = langPref;
      langSel.addEventListener("change", () => {
        langPref = langSel.value;
        localStorage.setItem(LANG_KEY, langPref);
        applyTranslations();
      });
    }

    const themeSel = document.getElementById("theme-select");
    if (themeSel) {
      themeSel.value = themePref;
      themeSel.addEventListener("change", () => {
        themePref = themeSel.value;
        localStorage.setItem(THEME_KEY, themePref);
        applyTheme();
      });
    }

    // Split download dropdown menu(s)
    document.querySelectorAll("[data-split-dl]").forEach(wrap => {
      const btn = wrap.querySelector(".split-arrow");
      const menu = wrap.querySelector(".split-menu");
      if (btn && menu) {
        btn.addEventListener("click", (e) => {
          e.stopPropagation();
          const open = menu.classList.toggle("open");
          btn.setAttribute("aria-expanded", open ? "true" : "false");
        });
      }
    });
    document.addEventListener("click", () => {
      document.querySelectorAll(".split-menu.open").forEach(m => m.classList.remove("open"));
    });

    // Filter drawer toggle
    const filterBtn = document.getElementById("filter-toggle");
    const filterDrawer = document.getElementById("filter-drawer");
    if (filterBtn && filterDrawer) {
      filterBtn.addEventListener("click", () => {
        filterDrawer.classList.toggle("open");
        filterBtn.classList.toggle("open");
      });
    }

    // Unified filtering for Home & Search page
    const searchInput = document.getElementById("pack-search");
    const cards = Array.from(document.querySelectorAll(".filterable-card"));
    const params = new URLSearchParams(window.location.search);

    let activeType = params.get("type") || "all";
    let activeVer = params.get("ver") || "all";
    let activeCat = params.get("cat") || "all";
    if (searchInput && params.get("q")) {
      searchInput.value = params.get("q");
      if (filterDrawer && (activeType !== "all" || activeVer !== "all" || activeCat !== "all")) {
        filterDrawer.classList.add("open");
        if (filterBtn) filterBtn.classList.add("open");
      }
    }

    function syncPills(groupAttr, val) {
      document.querySelectorAll(`[data-${groupAttr}]`).forEach(btn => {
        btn.classList.toggle("active", btn.getAttribute(`data-${groupAttr}`) === val);
      });
    }

    function runFilters() {
      if (!cards.length) return;
      const q = norm(searchInput ? searchInput.value : "");
      let visibleTotal = 0;

      cards.forEach(c => {
        const cType = c.getAttribute("data-type");
        const cCat = c.getAttribute("data-cat");
        const cVers = (c.getAttribute("data-vers") || "").split(",");
        const hay = norm(c.getAttribute("data-search"));

        const okType = activeType === "all" || cType === activeType;
        const okVer = activeVer === "all" || cVers.includes(activeVer);
        const okCat = activeCat === "all" || cCat === activeCat;
        const okQ = !q || hay.includes(q);
        const show = okType && okVer && okCat && okQ;
        c.style.display = show ? "flex" : "none";
        if (show) visibleTotal++;
      });

      const countEl = document.getElementById("results-num");
      if (countEl) countEl.textContent = String(visibleTotal);

      document.querySelectorAll("[data-section-grid]").forEach(sec => {
        const anyVis = Array.from(sec.querySelectorAll(".filterable-card")).some(c => c.style.display !== "none");
        const empty = sec.querySelector(".empty-state");
        if (empty) empty.style.display = anyVis ? "none" : "block";
      });

      const globalEmpty = document.getElementById("global-empty");
      if (globalEmpty) globalEmpty.style.display = visibleTotal === 0 ? "block" : "none";
    }

    document.querySelectorAll("[data-type-filter]").forEach(btn => {
      btn.addEventListener("click", () => {
        activeType = btn.getAttribute("data-type-filter");
        syncPills("type-filter", activeType);
        runFilters();
      });
    });
    document.querySelectorAll("[data-ver-filter]").forEach(btn => {
      btn.addEventListener("click", () => {
        activeVer = btn.getAttribute("data-ver-filter");
        syncPills("ver-filter", activeVer);
        runFilters();
      });
    });
    document.querySelectorAll("[data-cat-filter]").forEach(btn => {
      btn.addEventListener("click", () => {
        activeCat = btn.getAttribute("data-cat-filter");
        syncPills("cat-filter", activeCat);
        runFilters();
      });
    });

    if (searchInput) {
      searchInput.addEventListener("input", runFilters);
      searchInput.addEventListener("search", runFilters);
    }

    syncPills("type-filter", activeType);
    syncPills("ver-filter", activeVer);
    syncPills("cat-filter", activeCat);
    applyTranslations();
    runFilters();
  });
})();
