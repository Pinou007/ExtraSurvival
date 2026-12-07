(function() {
  const DATA = window.EXTRASURVIVAL_DATA;
  const LANG_KEY = "extrasurvival_lang";
  const THEME_KEY = "extrasurvival_theme";

  function norm(s) {
    return (s || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/œ/g, "oe")
      .replace(/æ/g, "ae")
      .trim();
  }

  function detectBrowserLang() {
    const saved = localStorage.getItem(LANG_KEY);
    if (saved && DATA.ui[saved]) return saved;
    const langs = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || "en"];
    for (const l of langs) {
      const code = String(l).slice(0, 2).toLowerCase();
      if (DATA.ui[code]) return code;
    }
    return "en";
  }

  let currentLang = detectBrowserLang();
  let currentTheme = localStorage.getItem(THEME_KEY) ||
    (window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", currentTheme);
    const btn = document.getElementById("theme-toggle");
    if (btn) {
      const t = DATA.ui[currentLang] || DATA.ui.en;
      const label = currentTheme === "dark" ? t.theme_light : t.theme_dark;
      const sunSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/></svg>';
      const moonSvg = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z"/></svg>';
      btn.innerHTML = (currentTheme === "dark" ? sunSvg : moonSvg) + "<span>" + label + "</span>";
    }
  }

  function applyTranslations() {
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

    // Pack & texture cards on index
    document.querySelectorAll("[data-pack-desc]").forEach(el => {
      const id = el.getAttribute("data-pack-desc");
      const pk = DATA.packs.find(p => p.id === id) || DATA.textures.find(x => x.id === id);
      if (pk && pk.desc[currentLang]) el.textContent = pk.desc[currentLang];
    });

    // Product detail page
    const detailRoot = document.getElementById("pack-detail-root");
    if (detailRoot) {
      const id = detailRoot.getAttribute("data-pack-id");
      const kind = detailRoot.getAttribute("data-pack-kind");
      const pk = DATA.packs.find(p => p.id === id) || DATA.textures.find(x => x.id === id);
      if (pk) {
        const descEl = document.getElementById("detail-desc");
        if (descEl) descEl.textContent = pk.desc[currentLang];
        const longEl = document.getElementById("detail-long-desc");
        if (longEl && pk.long_desc && pk.long_desc[currentLang]) {
          longEl.innerHTML = pk.long_desc[currentLang]
            .split("\n\n")
            .map(par => "<p>" + par + "</p>")
            .join("");
        }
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
    applyTheme();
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

    const themeBtn = document.getElementById("theme-toggle");
    if (themeBtn) {
      themeBtn.addEventListener("click", () => {
        currentTheme = currentTheme === "dark" ? "light" : "dark";
        localStorage.setItem(THEME_KEY, currentTheme);
        applyTheme();
      });
    }

    // Search & filter across both datapack cards & texture cards
    const search = document.getElementById("pack-search");
    const pills = document.querySelectorAll(".pill");
    const dpEmpty = document.getElementById("dp-empty");
    const txEmpty = document.getElementById("tx-empty");
    let activeCat = "all";

    function filterCards() {
      const q = norm(search ? search.value : "");
      let dpVisible = 0;
      document.querySelectorAll(".dp-card").forEach(card => {
        const cat = card.getAttribute("data-cat");
        const hay = norm(card.getAttribute("data-search"));
        const ok = (activeCat === "all" || cat === activeCat) && (!q || hay.includes(q));
        card.style.display = ok ? "flex" : "none";
        if (ok) dpVisible++;
      });
      if (dpEmpty) dpEmpty.style.display = dpVisible === 0 ? "block" : "none";

      let txVisible = 0;
      document.querySelectorAll(".tx-card").forEach(card => {
        const hay = norm(card.getAttribute("data-search"));
        const ok = !q || hay.includes(q);
        card.style.display = ok ? "flex" : "none";
        if (ok) txVisible++;
      });
      if (txEmpty) txEmpty.style.display = txVisible === 0 ? "block" : "none";
    }

    pills.forEach(p => p.addEventListener("click", () => {
      pills.forEach(x => x.classList.remove("active"));
      p.classList.add("active");
      activeCat = p.getAttribute("data-filter");
      filterCards();
    }));
    if (search) {
      search.addEventListener("input", filterCards);
      search.addEventListener("search", filterCards);
    }

    applyTranslations();
  });
})();
