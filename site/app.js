(function() {
  const DATA = window.EXTRASURVIVAL_DATA;
  const LANG_KEY = "extrasurvival_lang_v2";
  const THEME_KEY = "extrasurvival_theme_pref";
  const THEME_ORDER = ["system", "dark", "light"];

  function norm(s) {
    return (s || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/œ/g, "oe")
      .replace(/æ/g, "ae")
      .trim();
  }

  function detectLang() {
    const saved = localStorage.getItem(LANG_KEY);
    if (saved && DATA.ui[saved]) return saved;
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

  let currentLang = detectLang();
  let themePref = localStorage.getItem(THEME_KEY) || "system";

  const THEME_SVGS = {
    system: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg>',
    dark: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z"/></svg>',
    light: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/></svg>',
  };

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", resolveTheme(themePref));
    const btn = document.getElementById("theme-cycle");
    if (btn) {
      const t = DATA.ui[currentLang] || DATA.ui.en;
      const tipKey = themePref === "system" ? "theme_sys_title" : (themePref === "dark" ? "theme_dark_title" : "theme_light_title");
      btn.innerHTML = THEME_SVGS[themePref];
      btn.title = t[tipKey] || "";
      btn.setAttribute("aria-label", t[tipKey] || "Theme");
    }
  }
  applyTheme();

  if (window.matchMedia) {
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => {
      if (themePref === "system") applyTheme();
    });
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

    document.querySelectorAll("[data-item-desc]").forEach(el => {
      const id = el.getAttribute("data-item-desc");
      const item = DATA.catalog.find(x => x.id === id);
      if (item && item.desc[currentLang]) el.textContent = item.desc[currentLang];
    });

    const detailRoot = document.getElementById("pack-detail-root");
    if (detailRoot) {
      const id = detailRoot.getAttribute("data-pack-id");
      const kind = detailRoot.getAttribute("data-pack-kind");
      const pk = DATA.packs.find(p => p.id === id) || DATA.textures.find(x => x.id === id) || (DATA.plugins || []).find(pl => pl.id === id);
      if (pk) {
        const descEl = document.getElementById("detail-desc");
        if (descEl && pk.desc[currentLang]) descEl.textContent = pk.desc[currentLang];
        const featEl = document.getElementById("detail-features");
        if (featEl && pk.features && pk.features[currentLang]) {
          featEl.innerHTML = pk.features[currentLang].map(f => "<li>" + f + "</li>").join("");
        }
        const readmeEl = document.getElementById("detail-readme");
        if (readmeEl && DATA.readmes[id] && DATA.readmes[id][currentLang]) {
          readmeEl.innerHTML = DATA.readmes[id][currentLang];
        }
      }
      const instEl = document.getElementById("detail-install");
      if (instEl) {
        const steps = kind === "plugin" ? (t.plugin_install_steps || t.install_steps) : (kind === "texture" ? t.tex_install_steps : t.install_steps);
        instEl.innerHTML = steps.map(s => "<li>" + s + "</li>").join("");
      }
    }
    document.querySelectorAll("[data-carousel-desc]").forEach(el => {
      const id = el.getAttribute("data-carousel-desc");
      const item = DATA.catalog.find(x => x.id === id);
      if (item && item.desc[currentLang]) el.textContent = item.desc[currentLang];
    });
    applyTheme();
  }

  document.addEventListener("DOMContentLoaded", () => {
    const langSel = document.getElementById("lang-select");
    if (langSel) {
      langSel.value = currentLang;
      langSel.addEventListener("change", () => {
        currentLang = langSel.value;
        localStorage.setItem(LANG_KEY, currentLang);
        applyTranslations();
      });
    }

    const themeBtn = document.getElementById("theme-cycle");
    if (themeBtn) {
      themeBtn.addEventListener("click", () => {
        const idx = THEME_ORDER.indexOf(themePref);
        themePref = THEME_ORDER[(idx + 1) % THEME_ORDER.length];
        localStorage.setItem(THEME_KEY, themePref);
        applyTheme();
      });
    }

    // Split download dropdown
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
      document.querySelectorAll(".split-arrow").forEach(b => b.setAttribute("aria-expanded", "false"));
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

    // Search + Multi-Filter + Dual-Handle Version Range Slider
    const searchInput = document.getElementById("pack-search");
    const cards = Array.from(document.querySelectorAll(".filterable-card"));
    const verMin = document.getElementById("ver-min");
    const verMax = document.getElementById("ver-max");
    const verReadout = document.getElementById("ver-readout");
    const verFill = document.getElementById("ver-fill");
    const params = new URLSearchParams(window.location.search);

    let activeType = params.get("type") || "all";
    let activeEd = params.get("ed") || "all";
    let activeCat = params.get("cat") || "all";

    if (searchInput && params.get("q")) searchInput.value = params.get("q");
    if (filterDrawer && (activeType !== "all" || activeEd !== "all" || activeCat !== "all")) {
      filterDrawer.classList.add("open");
      if (filterBtn) filterBtn.classList.add("open");
    }

    function updateSliderVisuals() {
      if (!verMin || !verMax) return [0, DATA.versions.length - 1];
      let a = parseInt(verMin.value, 10);
      let b = parseInt(verMax.value, 10);
      if (a > b) {
        if (document.activeElement === verMin) { verMin.value = b; a = b; }
        else { verMax.value = a; b = a; }
      }
      const maxIdx = DATA.versions.length - 1;
      if (verReadout) verReadout.textContent = DATA.versions[a] + " — " + DATA.versions[b];
      if (verFill) {
        const leftPct = (a / maxIdx) * 100;
        const widthPct = ((b - a) / maxIdx) * 100;
        verFill.style.left = leftPct + "%";
        verFill.style.width = Math.max(widthPct, 2) + "%";
      }
      return [a, b];
    }

    function syncPills(groupAttr, val) {
      document.querySelectorAll(`[data-${groupAttr}]`).forEach(btn => {
        btn.classList.toggle("active", btn.getAttribute(`data-${groupAttr}`) === val);
      });
    }

    function runFilters() {
      const [sMin, sMax] = updateSliderVisuals();
      if (!cards.length) return;
      const q = norm(searchInput ? searchInput.value : "");
      let visibleTotal = 0;

      cards.forEach(c => {
        const cType = c.getAttribute("data-type");
        const cEd = c.getAttribute("data-edition");
        const cCat = c.getAttribute("data-cat");
        const cVmin = parseInt(c.getAttribute("data-vmin"), 10);
        const cVmax = parseInt(c.getAttribute("data-vmax"), 10);
        const hay = norm(c.getAttribute("data-search"));

        const okType = activeType === "all" || cType === activeType;
        const okEd = activeEd === "all" || cEd === activeEd;
        const okVer = cVmax >= sMin && cVmin <= sMax;
        const okCat = activeCat === "all" || cCat === activeCat;
        const okQ = !q || hay.includes(q);

        const show = okType && okEd && okVer && okCat && okQ;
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
    document.querySelectorAll("[data-ed-filter]").forEach(btn => {
      btn.addEventListener("click", () => {
        activeEd = btn.getAttribute("data-ed-filter");
        syncPills("ed-filter", activeEd);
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

    if (verMin) verMin.addEventListener("input", runFilters);
    if (verMax) verMax.addEventListener("input", runFilters);
    if (searchInput) {
      searchInput.addEventListener("input", runFilters);
      searchInput.addEventListener("search", runFilters);
    }

    syncPills("type-filter", activeType);
    syncPills("ed-filter", activeEd);
    syncPills("cat-filter", activeCat);

    // Burger menu toggle for SaaS sidebar on mobile
    const burgerBtn = document.getElementById("burger-btn");
    const mobileDrawer = document.getElementById("saas-sidebar");
    if (burgerBtn && mobileDrawer) {
      burgerBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        const isOpen = mobileDrawer.classList.toggle("open");
        burgerBtn.setAttribute("aria-expanded", isOpen ? "true" : "false");
      });
      document.addEventListener("click", (e) => {
        if (!mobileDrawer.contains(e.target) && e.target !== burgerBtn) {
          mobileDrawer.classList.remove("open");
          burgerBtn.setAttribute("aria-expanded", "false");
        }
      });
    }

    // Random Featured Carousel Banner (seamless continuous auto-scroll)
    const carouselTrack = document.getElementById("featured-carousel-track");
    if (carouselTrack && DATA.catalog && DATA.catalog.length) {
      const shuffled = DATA.catalog.slice();
      for (let i = shuffled.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        const tmp = shuffled[i];
        shuffled[i] = shuffled[j];
        shuffled[j] = tmp;
      }
      const renderCardHtml = (item) => {
        const vMinStr = DATA.versions[item.vmin] || "1.16";
        const vMaxStr = DATA.versions[item.vmax] || "26.2+";
        const fmt = item.type === "plugin" ? "Plugin" : (item.type === "texture" ? "Resource Pack" : "Datapack");
        const ed = item.edition === "bedrock" ? "Bedrock" : "Java";
        const cat = (item.cat || "survival").charAt(0).toUpperCase() + (item.cat || "survival").slice(1);
        const dlTxt = (DATA.ui[currentLang] && DATA.ui[currentLang].btn_card_download) || "Download";
        return `<a class="carousel-card" data-kind="${item.type}" href="${item.url}">` +
          `<img src="./assets/icons/${item.icon}" alt="${item.name}">` +
          `<div class="carousel-card-meta">` +
            `<div class="carousel-card-title">${item.name}</div>` +
            `<div class="carousel-card-sub" data-carousel-desc="${item.id}">${item.desc[currentLang] || item.desc.en}</div>` +
            `<div class="carousel-card-tags">` +
              `<span class="carousel-card-badge accent">${fmt}</span>` +
              `<span class="carousel-card-badge">${vMinStr} – ${vMaxStr}</span>` +
              `<span class="carousel-card-badge">${ed}</span>` +
              `<span class="carousel-card-badge">${cat}</span>` +
            `</div>` +
            `<span class="card-dl-btn" data-i18n="btn_card_download">${dlTxt}</span>` +
          `</div></a>`;
      };
      const cardsMarkup = shuffled.map(renderCardHtml).join("");
      carouselTrack.innerHTML = cardsMarkup + cardsMarkup;
    }

    // HyperFonts Download Choice Modal
    const hfModal = document.getElementById("hf-modal");
    const hfClose = document.getElementById("hf-modal-close");
    if (hfModal) {
      document.querySelectorAll("[data-hf-trigger]").forEach(el => {
        el.addEventListener("click", (e) => {
          e.preventDefault();
          hfModal.classList.add("open");
        });
      });
      if (hfClose) hfClose.addEventListener("click", () => hfModal.classList.remove("open"));
      hfModal.addEventListener("click", (e) => {
        if (e.target === hfModal) hfModal.classList.remove("open");
      });
    }

    // Bug Report Form -> pre-filled from URL params when coming from a product page
    const bugForm = document.getElementById("bug-report-form");
    const bugTypeInp = document.getElementById("bug-type");
    const bugItemInp = document.getElementById("bug-item");
    if (bugTypeInp && params.get("type")) {
      bugTypeInp.value = params.get("type");
    }
    if (bugItemInp && params.get("pack")) {
      bugItemInp.value = params.get("pack");
    }
    if (bugForm) {
      bugForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const bType = (bugTypeInp || {}).value || "Datapack";
        const bItem = ((bugItemInp || {}).value || "").trim() || "General";
        const bVer = (document.getElementById("bug-ver") || {}).value || "";
        const bEnv = (document.getElementById("bug-env") || {}).value || "";
        const bSev = (document.getElementById("bug-severity") || {}).value || "Normal";
        const bAddons = ((document.getElementById("bug-addons") || {}).value || "").trim();
        const bLogs = ((document.getElementById("bug-logs") || {}).value || "").trim();
        const bSum = ((document.getElementById("bug-summary") || {}).value || "").trim();
        const bDesc = ((document.getElementById("bug-desc") || {}).value || "").trim();
        const title = `[Bug][${bItem}] ${bSum || "Issue report"}`;
        const bodyLines = [
          `**Type:** ${bType}`,
          `**Pack / Plugin:** ${bItem}`,
          `**Minecraft Version:** ${bVer}`,
          `**Environment:** ${bEnv}`,
          `**Severity:** ${bSev}`,
        ];
        if (bAddons) bodyLines.push(`**Installed Addons / Mods / Plugins:** ${bAddons}`);
        bodyLines.push("", "### Description & Steps to Reproduce", bDesc);
        if (bLogs) bodyLines.push("", "### Error / Console Logs", "```", bLogs, "```");
        const ghUrl = "https://github.com/Pinou007/ExtraSurvival/issues/new?title=" +
          encodeURIComponent(title) + "&body=" + encodeURIComponent(bodyLines.join("\n"));
        window.open(ghUrl, "_blank", "noopener");
      });
    }

    applyTranslations();
    runFilters();
  });
})();
