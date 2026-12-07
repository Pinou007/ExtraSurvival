import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WS_ROOT = ROOT.parent

# ============================================================================
# 1. MULTILINGUAL TRANSLATIONS (FR / EN / ES / DE)
# ============================================================================

UI_I18N = {
    "fr": {
        "nav_search_placeholder": "Rechercher sur ExtraSurvival...",
        "nav_filters": "Filtres",
        "hero_title": "AMÉLIOREZ VOTRE SURVIE MINECRAFT",
        "hero_sub": "17 datapacks modulaires et 3 packs graphiques, légers et prêts pour le multijoueur.",
        "hero_cta": "Explorer les Datapacks",
        "hero_textures": "Packs de textures",
        "hero_bedrock": "Bedrock (Bientôt)",
        "search_placeholder": "Rechercher un pack, un objet, une version...",
        "filter_btn": "Filtres",
        "filter_type_label": "Type de contenu",
        "filter_ver_label": "Version Minecraft",
        "filter_cat_label": "Catégorie",
        "type_all": "Tous",
        "type_datapack": "Datapacks",
        "type_texture": "Packs de textures",
        "type_bedrock": "Addons Bedrock",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "ver_all": "Toutes versions",
        "filter_all": "Toutes",
        "filter_survival": "Survie",
        "filter_combat": "Combat",
        "filter_drops": "Drops & Loots",
        "filter_utility": "Utilitaire",
        "filter_world": "Monde & Crafts",
        "btn_card_download": "Télécharger",
        "btn_coming_soon": "Bientôt disponible",
        "btn_download_cf": "Télécharger sur CurseForge",
        "opt_curseforge": "Télécharger sur CurseForge",
        "opt_modrinth": "Télécharger sur Modrinth",
        "opt_github": "Télécharger sur GitHub",
        "opt_bedrock": "Addon Bedrock (.mcaddon) — Bientôt",
        "dp_title": "Datapacks Java Edition",
        "dp_sub": "17 packs modulaires sans conflit, avec overlays automatiques de 1.16 à 26.2+.",
        "textures_title": "Packs de Textures Hyper",
        "textures_sub": "Packs graphiques haute visibilité pour Minecraft Java Edition.",
        "bedrock_title": "Minecraft Bedrock & Addons",
        "bedrock_sub": "Section prête pour les futurs addons .mcaddon et packs .mcpack Bedrock Edition.",
        "search_title": "Recherche & Filtres",
        "search_sub": "Filtrez par type (Datapack, Pack de textures, Plugin, Mod, Addon Bedrock), version ou catégorie.",
        "results_count": "résultats",
        "back_home": "← Retour à l'accueil",
        "overview_h": "Documentation & README",
        "features_h": "Points clés",
        "commands_h": "Commandes & Paramètres",
        "info_h": "Informations",
        "compat_label": "Compatibilité",
        "compat_text": "Java 1.16 – 1.20.1 & 1.20.2 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+ (Vanilla, Sodium, OptiFine)",
        "category_label": "Catégorie",
        "platform_label": "Type",
        "install_h": "Installation (Datapack)",
        "install_steps": [
            "Téléchargez l'archive .zip correspondant à votre version Minecraft.",
            "Ouvrez .minecraft/saves/VotreMonde/datapacks.",
            "Glissez-y le .zip sans le décompresser.",
            "Lancez votre monde ou tapez /reload en jeu."
        ],
        "tex_install_h": "Installation (Pack de textures)",
        "tex_install_steps": [
            "Téléchargez l'archive .zip sur CurseForge, Modrinth ou GitHub.",
            "Dans Minecraft : Options → Packs de ressources → Ouvrir le dossier.",
            "Déplacez le .zip dans resourcepacks.",
            "Activez le pack dans la colonne de droite puis cliquez sur Terminé."
        ],
        "author_bio": "Créateur de jeux, outils Minecraft et contenus gaming. Retrouvez mes datapacks ExtraSurvival, mes packs graphiques Hyper et mes projets sur mes réseaux.",
        "footer_note": "ExtraSurvival • Créé par Pinou007 pour Minecraft Java & Bedrock Edition. Non affilié à Mojang ou Microsoft.",
        "lang_label": "Langue",
        "lang_auto": "Auto (Navigateur)",
        "theme_label": "Thème",
        "theme_auto": "Auto (Système)",
        "theme_light": "Clair",
        "theme_dark": "Sombre",
        "no_results": "Aucun résultat trouvé pour ces filtres.",
    },
    "en": {
        "nav_search_placeholder": "Search ExtraSurvival...",
        "nav_filters": "Filters",
        "hero_title": "UPGRADE YOUR MINECRAFT SURVIVAL",
        "hero_sub": "17 modular datapacks and 3 visual packs, lightweight and multiplayer-ready.",
        "hero_cta": "Browse Datapacks",
        "hero_textures": "Texture Packs",
        "hero_bedrock": "Bedrock (Soon)",
        "search_placeholder": "Search a pack, item, or version...",
        "filter_btn": "Filters",
        "filter_type_label": "Content Type",
        "filter_ver_label": "Minecraft Version",
        "filter_cat_label": "Category",
        "type_all": "All",
        "type_datapack": "Datapacks",
        "type_texture": "Texture Packs",
        "type_bedrock": "Bedrock Addons",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "ver_all": "All Versions",
        "filter_all": "All",
        "filter_survival": "Survival",
        "filter_combat": "Combat",
        "filter_drops": "Drops & Loot",
        "filter_utility": "Utility",
        "filter_world": "World & Crafting",
        "btn_card_download": "Download",
        "btn_coming_soon": "Coming Soon",
        "btn_download_cf": "Download on CurseForge",
        "opt_curseforge": "Download on CurseForge",
        "opt_modrinth": "Download on Modrinth",
        "opt_github": "Download on GitHub",
        "opt_bedrock": "Bedrock Addon (.mcaddon) — Coming Soon",
        "dp_title": "Java Edition Datapacks",
        "dp_sub": "17 conflict-free modular packs with automatic overlays from 1.16 to 26.2+.",
        "textures_title": "Hyper Texture Packs",
        "textures_sub": "High-visibility companion resource packs for Minecraft Java Edition.",
        "bedrock_title": "Minecraft Bedrock & Addons",
        "bedrock_sub": "Dedicated hub ready for upcoming Bedrock .mcaddon and .mcpack releases.",
        "search_title": "Search & Filters",
        "search_sub": "Filter by format (Datapack, Texture Pack, Plugin, Mod, Bedrock Addon), version, or category.",
        "results_count": "results",
        "back_home": "← Back to home",
        "overview_h": "Documentation & README",
        "features_h": "Highlights",
        "commands_h": "Commands & Settings",
        "info_h": "Package Info",
        "compat_label": "Compatibility",
        "compat_text": "Java 1.16 – 1.20.1 & 1.20.2 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+ (Vanilla, Sodium, OptiFine)",
        "category_label": "Category",
        "platform_label": "Format",
        "install_h": "Installation (Datapack)",
        "install_steps": [
            "Download the .zip matching your Minecraft version.",
            "Open .minecraft/saves/YourWorld/datapacks.",
            "Drop the .zip archive inside without extracting.",
            "Join the world or run /reload in-game."
        ],
        "tex_install_h": "Installation (Resource Pack)",
        "tex_install_steps": [
            "Download the .zip from CurseForge, Modrinth, or GitHub.",
            "In Minecraft: Options → Resource Packs → Open Pack Folder.",
            "Move the .zip archive into resourcepacks.",
            "Enable the pack in Selected and click Done."
        ],
        "author_bio": "Indie developer & Minecraft creator behind ExtraSurvival datapacks, Hyper resource packs, and upcoming Bedrock addons.",
        "footer_note": "ExtraSurvival • Built by Pinou007 for Minecraft Java & Bedrock Edition. Not affiliated with Mojang or Microsoft.",
        "lang_label": "Language",
        "lang_auto": "Auto (Browser)",
        "theme_label": "Theme",
        "theme_auto": "Auto (System)",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "no_results": "No packs match the active filters.",
    },
    "es": {
        "nav_search_placeholder": "Buscar en ExtraSurvival...",
        "nav_filters": "Filtros",
        "hero_title": "MEJORA TU SUPERVIVENCIA MINECRAFT",
        "hero_sub": "17 datapacks modulares y 3 packs visuales, ligeros y listos para servidores.",
        "hero_cta": "Ver Datapacks",
        "hero_textures": "Packs de Texturas",
        "hero_bedrock": "Bedrock (Pronto)",
        "search_placeholder": "Buscar pack, función o versión...",
        "filter_btn": "Filtros",
        "filter_type_label": "Tipo",
        "filter_ver_label": "Versión",
        "filter_cat_label": "Categoría",
        "type_all": "Todos",
        "type_datapack": "Datapacks",
        "type_texture": "Packs de Texturas",
        "type_bedrock": "Addons Bedrock",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "ver_all": "Todas",
        "filter_all": "Todas",
        "filter_survival": "Supervivencia",
        "filter_combat": "Combate",
        "filter_drops": "Drops y Botín",
        "filter_utility": "Utilidad",
        "filter_world": "Mundo y Crafteos",
        "btn_card_download": "Descargar",
        "btn_coming_soon": "Próximamente",
        "btn_download_cf": "Descargar en CurseForge",
        "opt_curseforge": "Descargar en CurseForge",
        "opt_modrinth": "Descargar en Modrinth",
        "opt_github": "Descargar en GitHub",
        "opt_bedrock": "Addon Bedrock (.mcaddon) — Próximamente",
        "dp_title": "Datapacks Java Edition",
        "dp_sub": "17 packs modulares sin conflictos desde la 1.16 hasta la 26.2+.",
        "textures_title": "Packs de Texturas Hyper",
        "textures_sub": "Packs visuales complementarios para Minecraft Java Edition.",
        "bedrock_title": "Minecraft Bedrock y Addons",
        "bedrock_sub": "Espacio preparado para los futuros addons .mcaddon y packs .mcpack.",
        "search_title": "Búsqueda y Filtros",
        "search_sub": "Filtra por tipo, versión de Minecraft o categoría.",
        "results_count": "resultados",
        "back_home": "← Volver al inicio",
        "overview_h": "Documentación y README",
        "features_h": "Puntos clave",
        "commands_h": "Comandos y Ajustes",
        "info_h": "Información",
        "compat_label": "Compatibilidad",
        "compat_text": "Java 1.16 – 1.20.1 y 1.20.2 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+ (Vanilla, Sodium, OptiFine)",
        "category_label": "Categoría",
        "platform_label": "Formato",
        "install_h": "Instalación (Datapack)",
        "install_steps": [
            "Descarga el .zip para tu versión de Minecraft.",
            "Abre .minecraft/saves/TuMundo/datapacks.",
            "Coloca el .zip dentro sin extraer.",
            "Carga el mundo o ejecuta /reload."
        ],
        "tex_install_h": "Instalación (Texturas)",
        "tex_install_steps": [
            "Descarga el .zip en CurseForge, Modrinth o GitHub.",
            "En Minecraft: Opciones → Paquetes de recursos → Abrir carpeta.",
            "Mueve el .zip a resourcepacks.",
            "Actívalo y pulsa Aceptar."
        ],
        "author_bio": "Creador de herramientas y packs para Minecraft: datapacks ExtraSurvival, packs visuales Hyper y futuros addons Bedrock.",
        "footer_note": "ExtraSurvival • Creado por Pinou007 para Minecraft Java & Bedrock Edition. No afiliado a Mojang ni Microsoft.",
        "lang_label": "Idioma",
        "lang_auto": "Auto (Navegador)",
        "theme_label": "Tema",
        "theme_auto": "Auto (Sistema)",
        "theme_light": "Claro",
        "theme_dark": "Oscuro",
        "no_results": "No hay resultados con esos filtros.",
    },
    "de": {
        "nav_search_placeholder": "ExtraSurvival durchsuchen...",
        "nav_filters": "Filter",
        "hero_title": "VERBESSERE DEIN MINECRAFT SURVIVAL",
        "hero_sub": "17 modulare Datapacks und 3 Grafikpakete — leichtgewichtig und bereit für Server.",
        "hero_cta": "Datapacks ansehen",
        "hero_textures": "Texturpakete",
        "hero_bedrock": "Bedrock (Bald)",
        "search_placeholder": "Pack, Funktion oder Version suchen...",
        "filter_btn": "Filter",
        "filter_type_label": "Inhaltstyp",
        "filter_ver_label": "Minecraft-Version",
        "filter_cat_label": "Kategorie",
        "type_all": "Alle",
        "type_datapack": "Datapacks",
        "type_texture": "Texturpakete",
        "type_bedrock": "Bedrock-Addons",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "ver_all": "Alle Versionen",
        "filter_all": "Alle",
        "filter_survival": "Survival",
        "filter_combat": "Kampf",
        "filter_drops": "Drops & Beute",
        "filter_utility": "Werkzeuge",
        "filter_world": "Welt & Rezepte",
        "btn_card_download": "Herunterladen",
        "btn_coming_soon": "Demnächst",
        "btn_download_cf": "Auf CurseForge laden",
        "opt_curseforge": "Auf CurseForge laden",
        "opt_modrinth": "Auf Modrinth laden",
        "opt_github": "Auf GitHub laden",
        "opt_bedrock": "Bedrock-Addon (.mcaddon) — Demnächst",
        "dp_title": "Java Edition Datapacks",
        "dp_sub": "17 konfliktfreie modulare Pakete für 1.16 bis 26.2+.",
        "textures_title": "Hyper Texturpakete",
        "textures_sub": "Hochkontrast-Ressourcenpakete für Minecraft Java Edition.",
        "bedrock_title": "Minecraft Bedrock & Addons",
        "bedrock_sub": "Vorbereitet für kommende Bedrock .mcaddon- und .mcpack-Pakete.",
        "search_title": "Suche & Filter",
        "search_sub": "Nach Typ, Minecraft-Version oder Kategorie filtern.",
        "results_count": "Ergebnisse",
        "back_home": "← Zurück zur Startseite",
        "overview_h": "Dokumentation & README",
        "features_h": "Highlights",
        "commands_h": "Befehle & Einstellungen",
        "info_h": "Paket-Info",
        "compat_label": "Kompatibilität",
        "compat_text": "Java 1.16 – 1.20.1 & 1.20.2 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+ (Vanilla, Sodium, OptiFine)",
        "category_label": "Kategorie",
        "platform_label": "Format",
        "install_h": "Installation (Datapack)",
        "install_steps": [
            "Lade die .zip-Datei passend zu deiner Version herunter.",
            "Öffne .minecraft/saves/DeineWelt/datapacks.",
            "Lege die .zip-Datei unentpackt hinein.",
            "Starte die Welt oder führe /reload aus."
        ],
        "tex_install_h": "Installation (Texturpaket)",
        "tex_install_steps": [
            "Lade die .zip-Datei über CurseForge, Modrinth oder GitHub.",
            "In Minecraft: Optionen → Ressourcenpakete → Ordner öffnen.",
            "Lege die .zip-Datei in resourcepacks ab.",
            "Aktiviere das Paket und klicke auf Fertig."
        ],
        "author_bio": "Entwickler und Creator der ExtraSurvival-Datapacks, Hyper-Texturpakete und kommender Bedrock-Addons.",
        "footer_note": "ExtraSurvival • Erstellt von Pinou007 für Minecraft Java & Bedrock Edition. Nicht mit Mojang oder Microsoft verbunden.",
        "lang_label": "Sprache",
        "lang_auto": "Auto (Browser)",
        "theme_label": "Design",
        "theme_auto": "Auto (System)",
        "theme_light": "Hell",
        "theme_dark": "Dunkel",
        "no_results": "Keine passenden Pakete gefunden.",
    },
}

SVGS = {
    "all": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><rect x="1.5" y="1.5" width="5.5" height="5.5" rx="1"/><rect x="9" y="1.5" width="5.5" height="5.5" rx="1"/><rect x="1.5" y="9" width="5.5" height="5.5" rx="1"/><rect x="9" y="9" width="5.5" height="5.5" rx="1"/></svg>',
    "survival": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 1.5L2.5 3.8v4.1c0 3.3 2.3 5.9 5.5 6.6 3.2-.7 5.5-3.3 5.5-6.6V3.8L8 1.5z"/></svg>',
    "combat": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 13L13 3M13 13L3 3M4 10l2 2M12 10l-2 2"/></svg>',
    "drops": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="4" width="12" height="9.5" rx="1.2"/><path d="M2 8h12M6.8 7v2.5h2.4V7"/></svg>',
    "utility": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M3 13l7-7M8.5 3.5c2 0 4 1.5 4.5 4M6 4l4 4"/></svg>',
    "world": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><polygon points="8,1.5 14,4.8 14,11.2 8,14.5 2,11.2 2,4.8"/><path d="M8 8v6.5M8 8l6-3.2M8 8L2 4.8"/></svg>',
    "filter": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M2 3h12l-4.5 5.2v4.3l-3-1.5V8.2L2 3z"/></svg>',
    "datapack": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3 3h10v10H3z"/><path d="M6 6h4v4H6z"/></svg>',
    "texture": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="1.5"/><circle cx="6" cy="6" r="1.2"/><path d="M2.5 12l3.5-3.5 2.5 2 3-3.5 2 2.5"/></svg>',
    "bedrock": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M2 3h12v3H2zm1 4h10v6H3zm2 1.5v3h6v-3z"/></svg>',
    "plugin": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M6 2v3M10 2v3M4 5h8v3a4 4 0 01-8 0V5zM8 12v2.5"/></svg>',
    "mod": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v2M8 12.5v2M1.5 8h2M12.5 8h2"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19.59 6.69a4.83 4.83 0 01-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 01-2.88 2.5 2.89 2.89 0 01-2.89-2.89 2.89 2.89 0 012.89-2.89c.28 0 .54.04.79.1v-3.5a6.37 6.37 0 00-.79-.05A6.34 6.34 0 003.15 15.2a6.34 6.34 0 006.34 6.34 6.34 6.34 0 006.34-6.34V8.8a8.26 8.26 0 004.76 1.52V6.86a4.85 4.85 0 01-1-.17z"/></svg>',
    "discord": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.32 4.37A19.8 19.8 0 0015.44 2.8a.08.08 0 00-.08.04c-.21.38-.45.88-.61 1.27a18.27 18.27 0 00-5.5 0c-.16-.4-.4-.89-.61-1.27a.08.08 0 00-.08-.04A19.74 19.74 0 003.68 4.37a.07.07 0 00-.03.03C.54 9.05-.32 13.58.1 18.06a.08.08 0 00.03.06 19.9 19.9 0 005.99 3.03.08.08 0 00.09-.03c.46-.63.87-1.3 1.23-2a.08.08 0 00-.04-.11 13.1 13.1 0 01-1.87-.89.08.08 0 01-.01-.13c.13-.09.25-.19.37-.29a.08.08 0 01.08-.01c3.93 1.79 8.18 1.79 12.07 0a.08.08 0 01.08.01c.12.1.24.2.37.29a.08.08 0 01-.01.13c-.6.35-1.22.65-1.87.89a.08.08 0 00-.04.11c.36.7.77 1.37 1.23 2a.08.08 0 00.09.03 19.84 19.84 0 006-3.03.08.08 0 00.03-.06c.5-5.18-.84-9.68-3.55-13.66a.06.06 0 00-.03-.03zM8.02 15.33c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.34-.96 2.42-2.16 2.42zm7.97 0c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.34-.95 2.42-2.16 2.42z"/></svg>',
    "itch": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3.13 1.34C2.08 1.96 1.02 3.36 1 4.18v1.1c0 1.39 1.3 2.61 2.48 2.61 1.42 0 2.6-1.17 2.6-2.57 0 1.4 1.14 2.57 2.56 2.57 1.41 0 2.52-1.17 2.52-2.57 0 1.4 1.19 2.57 2.61 2.57h.05c1.41 0 2.55-1.17 2.55-2.57 0 1.4 1.18 2.57 2.6 2.57 1.18 0 2.48-1.22 2.48-2.61v-1.1c-.02-.82-1.08-2.22-2.13-2.84H3.13zM6.04 9.54c-.83.75-2.19.86-3.04.22v10.17c0 1.38.71 2.27 2.09 2.27h13.82c1.38 0 2.09-.89 2.09-2.27V9.76c-.85.64-2.21.53-3.04-.22-.86.75-2.27.79-3.17.07-.89.73-2.31.73-3.2 0-.89.72-2.31.68-3.17-.07zm3.33 2.44h5.26l1.75 3.63h-1.8v2.93H9.42v-2.93h-1.8l1.75-3.63z"/></svg>',
    "spotify": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 100 20 10 10 0 000-20zm4.59 14.42a.62.62 0 01-.86.21c-2.35-1.44-5.31-1.76-8.8-.96a.62.62 0 01-.28-1.22c3.82-.87 7.1-.5 9.73 1.11.3.18.39.57.21.86zm1.22-2.72a.78.78 0 01-1.07.26c-2.69-1.65-6.79-2.13-9.97-1.16a.78.78 0 11-.46-1.49c3.63-1.1 8.15-.57 11.24 1.33.37.23.48.71.26 1.06zm.11-2.83C14.7 8.95 9.37 8.77 6.3 9.7a.93.93 0 11-.54-1.78c3.52-1.07 9.4-.86 13.11 1.34a.93.93 0 01-.95 1.61z"/></svg>',
    "github": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 00-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 015 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.57 4.93.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0012 2z"/></svg>',
    "email": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
}

PACKS = [
    {
        "id": "ExtraHyperSurvival",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "survival",
        "ns": "extrahypersurvival",
        "desc": {
            "fr": "Le pack tout-en-un combinant les 16 datapacks ExtraSurvival sans aucun conflit de loot tables.",
            "en": "The all-in-one bundle combining all 16 ExtraSurvival datapacks with zero loot table conflicts.",
            "es": "El paquete todo-en-uno que combina los 16 datapacks sin conflictos de tablas de botín.",
            "de": "Das Komplettpaket mit allen 16 Datapacks ohne Loot-Table-Konflikte.",
        },
        "long_desc": {
            "fr": "ExtraHyperSurvival rassemble les 16 datapacks ExtraSurvival en une seule archive prête pour la survie et le multijoueur, sans conflit de loot tables.",
            "en": "ExtraHyperSurvival unifies all 16 ExtraSurvival datapacks into one conflict-free archive ready for solo and SMP servers.",
            "es": "ExtraHyperSurvival combina los 16 datapacks ExtraSurvival en un único archivo sin conflictos.",
            "de": "ExtraHyperSurvival vereint alle 16 ExtraSurvival-Datapacks konfliktfrei in einer Datei.",
        },
        "features": {
            "fr": ["Inclut les 16 modules Extra* en un seul zip", "Aucune collision entre MobHeads et MobEggDrops", "Chaque module activable/désactivable indépendamment", "Overlays 1.16 à 26.2+"],
            "en": ["Includes all 16 Extra* modules in one archive", "Zero conflict between MobHeads and MobEggDrops", "Each module can be toggled independently", "Automatic overlays for 1.16 through 26.2+"],
            "es": ["Incluye los 16 módulos Extra* en un archivo", "Sin conflictos entre MobHeads y MobEggDrops", "Cada módulo se puede activar o desactivar por separado", "Compatible 1.16 – 26.2+"],
            "de": ["Enthält alle 16 Extra*-Module in einer Datei", "Kein Konflikt zwischen MobHeads und MobEggDrops", "Jedes Modul einzeln umschaltbar", "Kompatibel 1.16 – 26.2+"],
        },
        "cmds": ["/function extranophantoms:enable", "/function extraantimobgrief:settings", "/function extracraftrecipes:list", "/function extramultitool:give_diamond"],
    },
    {
        "id": "ExtraNoPhantoms",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "survival",
        "ns": "extranophantoms",
        "desc": {
            "fr": "Désactive le spawn naturel et manuel des fantômes avec avertissement dans le chat.",
            "en": "Disables natural and manual phantom spawning with a clear chat warning on spawn egg use.",
            "es": "Desactiva la aparición natural y manual de fantasmas con aviso en el chat.",
            "de": "Deaktiviert natürliches und manuelles Spawnen von Phantomen mit Chat-Hinweis.",
        },
        "long_desc": {
            "fr": "Empêche l'apparition des fantômes la nuit et bloque les œufs/commandes de spawn avec un avertissement dans le chat.",
            "en": "ExtraNoPhantoms eliminates Phantom annoyance cleanly on servers and solo worlds by blocking both natural insomnia spawns and manual spawn eggs.",
            "es": "ExtraNoPhantoms elimina la aparición natural de fantasmas y bloquea huevos generadores con aviso en el chat.",
            "de": "ExtraNoPhantoms deaktiviert natürliches und manuelles Spawnen von Phantomen inklusive Chat-Hinweis.",
        },
        "features": {
            "fr": ["Désactive doInsomnia / spawn_phantoms", "Bloque les œufs de spawn et /summon", "Message d'alerte lors d'un clic avec un œuf de fantôme"],
            "en": ["Disables doInsomnia / spawn_phantoms", "Blocks spawn eggs and /summon", "Chat warning when clicking a Phantom Spawn Egg"],
            "es": ["Desactiva doInsomnia / spawn_phantoms", "Bloquea huevos generadores y /summon", "Aviso en el chat al usar un huevo de fantasma"],
            "de": ["Deaktiviert doInsomnia / spawn_phantoms", "Blockiert Spawn-Eier und /summon", "Chat-Warnung bei Klick mit Phantom-Ei"],
        },
        "cmds": ["/function extranophantoms:disable", "/function extranophantoms:enable", "/function extranophantoms:status"],
    },
    {
        "id": "ExtraAntiMobGrief",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "survival",
        "ns": "extraantimobgrief",
        "desc": {
            "fr": "Empêche tous les mobs (Creepers, Endermen, Ghasts, Withers...) de casser vos blocs, avec option fantômes.",
            "en": "Prevents all mobs from griefing blocks, plus an optional Phantom toggle (OFF by default) in settings.",
            "es": "Evita que todos los mobs destruyan bloques, con opción de fantasmas en ajustes.",
            "de": "Verhindert Block-Griefing durch alle Mobs, inkl. optionaler Phantom-Einstellung.",
        },
        "long_desc": {
            "fr": "Protège vos constructions contre les Creepers, Endermen, Ghasts, Withers et Zombies sans casser les fermes à villageois.",
            "en": "Protect builds and redstone contraptions without disabling standard gameplay. Stops Creepers, Endermen, Ghasts, Withers, and door-breaking Zombies, with /settings Phantom toggle.",
            "es": "Protege tus construcciones frente a Creepers, Endermen, Ghasts y Withers con menú de ajustes.",
            "de": "Schützt Gebäude vor Creepern, Endermen, Ghasts und Withers inkl. Einstellungsmenü.",
        },
        "features": {
            "fr": ["Bloque Endermen, Creepers, Ghasts, Withers et Zombies", "Menu interactif cliquable dans le chat", "Option fantômes intégrée (désactivée de base)"],
            "en": ["Blocks Endermen, Creepers, Ghasts, Withers, and Zombies", "Interactive clickable settings menu in chat", "Built-in optional Phantom toggle (disabled by default)"],
            "es": ["Bloquea Endermen, Creepers, Ghasts, Withers y Zombies", "Menú interactivo /function extraantimobgrief:settings", "Bloqueo opcional de fantasmas"],
            "de": ["Blockiert Endermen, Creeper, Ghasts, Wither und Zombies", "Interaktives Menü via /function extraantimobgrief:settings", "Optionaler Phantom-Schutz"],
        },
        "cmds": ["/function extraantimobgrief:settings", "/function extraantimobgrief:phantoms_on", "/function extraantimobgrief:phantoms_off", "/function extraantimobgrief:disable", "/function extraantimobgrief:enable"],
    },
    {
        "id": "ExtraMobHeads",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "drops",
        "ns": "extramobheads",
        "desc": {
            "fr": "Ajoute une chance équilibrée de drop de tête sur les mobs tués, augmentée par Butin (Looting).",
            "en": "Adds balanced mob head drops on player kills, boosted by Looting while preserving all vanilla drops.",
            "es": "Añade probabilidad de obtener cabezas de mobs al matarlos, mejorada con Botín.",
            "de": "Fügt ausgewogene Mob-Kopf-Drops bei Spielerkills hinzu, erhöht durch Plünderung.",
        },
        "long_desc": {
            "fr": "Ajoute des drops de têtes de mobs équilibrés sur chaque élimination par joueur tout en gardant 100 % des loots vanilla.",
            "en": "ExtraMobHeads adds a clean bonus loot pool onto vanilla mob loot tables triggered only by player kills, preserving 100% of normal drops.",
            "es": "Colecciona cabezas de mobs conservando el 100 % del botín vanilla.",
            "de": "Sammle Trophäenköpfe aller Mobs bei vollem Erhalt aller Vanilla-Drops.",
        },
        "features": {
            "fr": ["10 % à 20 % de base selon la rareté (100 % Bosses)", "Bonus Butin (Looting I–III) jusqu'à 35 %", "100 % des loots vanilla conservés"],
            "en": ["10% to 20% base chance by rarity (100% Bosses)", "Looting I–III bonus up to 35%", "Preserves 100% of vanilla drops"],
            "es": ["10 % a 20 % base según rareza (100 % Jefes)", "Bonus de Botín hasta 35 %", "Conserva el 100 % del botín vanilla"],
            "de": ["10 % bis 20 % Basischance (100 % Bosse)", "Plünderung-Bonus bis 35 %", "Alle Vanilla-Drops bleiben erhalten"],
        },
        "cmds": ["Automatic on player kill (see probability table in README below)"],
    },
    {
        "id": "ExtraMobEggDrops",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "drops",
        "ns": "extramobeggdrops",
        "desc": {
            "fr": "Permet d'obtenir le véritable œuf de spawn officiel de n'importe quel mob du jeu avec un taux rare.",
            "en": "Grants a rare chance to drop the official spawn egg for every mob in Minecraft when killed by a player.",
            "es": "Añade una probabilidad rara de soltar el huevo generador oficial de cualquier mob.",
            "de": "Gibt eine seltene Chance auf das offizielle Spawn-Ei jedes Mobs bei Spielerkills.",
        },
        "long_desc": {
            "fr": "Obtenez les véritables œufs de spawn des 88 créatures du jeu avec des taux adaptés aux mobs passifs, hostiles et élites.",
            "en": "ExtraMobEggDrops assigns official Minecraft Spawn Egg drops to all 88 supported mobs killed by a player, scaled with Looting.",
            "es": "Obtén el huevo generador oficial de los 88 mobs del juego al derrotarlos.",
            "de": "Erhalte offizielle Spawn-Eier aller 88 Mobs bei Spielerkills.",
        },
        "features": {
            "fr": ["Couvre les 88 mobs ayant un œuf officiel", "12 % sur les animaux classiques (vache, poule, cochon, mouton)", "Boosté par l'enchantement Butin (Looting I–III)"],
            "en": ["Covers all 88 mobs with official spawn eggs", "12% base chance on classic farm mobs (cow, chicken, pig, sheep)", "Boosted by Looting I–III enchantment"],
            "es": ["Cubre los 88 mobs con huevo oficial", "12 % base en animales clásicos", "Aumenta con el encantamiento Botín"],
            "de": ["Deckt alle 88 Mobs mit offiziellem Spawn-Ei ab", "12 % Basis bei Nutztieren", "Erhöht durch Plünderung"],
        },
        "cmds": ["Automatic on player kill (see probability table in README below)"],
    },
    {
        "id": "ExtraPlayerHeadDrop",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "drops",
        "ns": "extraplayerheaddrop",
        "desc": {
            "fr": "Fait tomber la tête du joueur vaincu avec son skin exact lors d'un combat PvP.",
            "en": "Drops the defeated player's head with their exact skin during PvP combat.",
            "es": "Suelta la cabeza del jugador derrotado con su skin en combate PvP.",
            "de": "Lässt den Kopf des besiegten Spielers mit seinem Skin im PvP fallen.",
        },
        "long_desc": {
            "fr": "Fait tomber la tête du joueur vaincu en PvP avec son skin live via minecraft:fill_player_head.",
            "en": "Whenever one player defeats another, the victim drops a player head populated natively with their live Minecraft skin using minecraft:fill_player_head.",
            "es": "Al derrotar a un jugador en PvP, deja caer su cabeza con su skin exacto.",
            "de": "Bei jedem PvP-Kill droppt der besiegte Spieler seinen eigenen Spielerkopf mit aktuellem Skin.",
        },
        "features": {
            "fr": ["Utilise minecraft:fill_player_head natif", "Déclenché uniquement sur kill par joueur", "Activable/désactivable à chaud"],
            "en": ["Uses native minecraft:fill_player_head", "Triggers only on player kills", "Toggleable anytime"],
            "es": ["Usa minecraft:fill_player_head nativo", "Solo al matar un jugador", "Activable/desactivable"],
            "de": ["Nutzt natives minecraft:fill_player_head", "Nur bei Spielerkills", "Jederzeit umschaltbar"],
        },
        "cmds": ["/function extraplayerheaddrop:disable", "/function extraplayerheaddrop:enable", "/function extraplayerheaddrop:status"],
    },
    {
        "id": "ExtraOldPvP",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "combat",
        "ns": "extraoldpvp",
        "desc": {
            "fr": "Restaure le PvP spam-click façon Minecraft 1.8 en supprimant le cooldown d'attaque.",
            "en": "Restores 1.8-style spam-click PvP by removing the attack cooldown.",
            "es": "Restaura el PvP estilo 1.8 sin enfriamiento de ataque.",
            "de": "Stellt das 1.8-Spam-Click-PvP ohne Angriffs-Cooldown wieder her.",
        },
        "long_desc": {
            "fr": "Restaure la vitesse d'attaque instantanée façon 1.8 en réglant attack_speed à 1024 et remet 4.0 à la désactivation.",
            "en": "Bring back classic 1.8 spam-click combat by removing weapon swing cooldowns, cleanly restoring vanilla 4.0 speed when disabled.",
            "es": "Recupera el combate PvP 1.8 eliminando el cooldown de armas.",
            "de": "Bringt 1.8-PvP ohne Angriffs-Cooldown zurück.",
        },
        "features": {
            "fr": ["Vitesse d'attaque réglée à 1024", "Restaure 4.0 automatiquement à la désactivation", "Compatible 1.16 à 26.2+"],
            "en": ["Sets attack speed to 1024", "Cleanly restores 4.0 when disabled", "Compatible with 1.16 to 26.2+"],
            "es": ["Velocidad de ataque a 1024", "Restaura 4.0 al desactivar", "Compatible 1.16 a 26.2+"],
            "de": ["Angriffsgeschwindigkeit auf 1024", "Setzt beim Deaktivieren auf 4.0 zurück", "Kompatibel 1.16 bis 26.2+"],
        },
        "cmds": ["/function extraoldpvp:disable", "/function extraoldpvp:enable", "/function extraoldpvp:status"],
    },
    {
        "id": "ExtraMobHealthBar",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "combat",
        "ns": "extramobhealthbar",
        "desc": {
            "fr": "Affiche des cœurs ❤ au-dessus des mobs frappés puis restaure leur nom normal après 5 secondes.",
            "en": "Displays heart emojis ❤ above damaged mobs and restores normal nametags after 5 seconds.",
            "es": "Muestra corazones ❤ sobre los mobs golpeados y desaparece tras 5 segundos.",
            "de": "Zeigt Herz-Emojis ❤ über getroffenen Mobs und blendet sie nach 5 Sekunden aus.",
        },
        "long_desc": {
            "fr": "Affiche la vie des créatures avec des cœurs colorés ❤ lorsqu'elles sont frappées et disparaît au bout de 5 secondes.",
            "en": "Displays colored heart symbols ❤ above damaged mobs and hides automatically after 5 seconds without overwriting named pets.",
            "es": "Visualiza corazones ❤ sobre enemigos golpeados durante 5 segundos.",
            "de": "Zeigt Herz-Symbole ❤ über getroffenen Mobs für 5 Sekunden an.",
        },
        "features": {
            "fr": ["Affichage en cœurs ❤ selon la vie restante", "Ne modifie pas les animaux déjà renommés", "Disparition automatique après 5 secondes"],
            "en": ["Heart emojis ❤ matching remaining HP", "Never overwrites player-named pets", "Auto-hides after 5 seconds out of combat"],
            "es": ["Corazones ❤ según la vida restante", "Respeta mascotas con etiqueta", "Se oculta tras 5 segundos"],
            "de": ["Herz-Emojis ❤ passend zu LP", "Überschreibt keine benannten Haustiere", "Blendet nach 5 Sekunden aus"],
        },
        "cmds": ["/function extramobhealthbar:disable", "/function extramobhealthbar:enable", "/function extramobhealthbar:status"],
    },
    {
        "id": "ExtraDeathBan",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "combat",
        "ns": "extradeathban",
        "desc": {
            "fr": "Verrouille les joueurs morts pendant 30 min (configurable) en Spectateur sur leur bloc de mort avec Title.",
            "en": "Locks dead players in Spectator on their death block for 30 min (configurable) with a live countdown title.",
            "es": "Bloquea a los jugadores muertos en Espectador en su bloque de muerte con cuenta regresiva.",
            "de": "Sperrt gestorbene Spieler im Zuschauermodus am Todesblock mit Countdown-Title.",
        },
        "long_desc": {
            "fr": "Verrouille temporairement le joueur décédé en mode Spectateur à son point de mort avec un Title compte à rebours propre (30 min par défaut).",
            "en": "Locks dead players in Spectator mode on their exact death block and displays a live countdown title (MM:SS) with configurable 5m / 10m / 30m presets.",
            "es": "Bloquea en modo Espectador en el punto exacto de muerte con contador en pantalla.",
            "de": "Fixiert gestorbene Spieler im Zuschauermodus am Todesblock mit MM:SS-Countdown.",
        },
        "features": {
            "fr": ["Title propre avec minutes et secondes restantes", "Position verrouillée sur le bloc exact de la mort", "Durée configurable (5m, 10m, 30m) et déban rapide"],
            "en": ["Clean title showing remaining MM:SS", "Locked in Spectator on exact death block", "Configurable duration (5m, 10m, 30m) & instant unban"],
            "es": ["Título limpio con tiempo restante", "Bloqueado en Espectador en el punto de muerte", "Duración configurable (5m, 10m, 30m)"],
            "de": ["Sauberer Title mit Restzeit MM:SS", "Am Todesblock fixiert", "Konfigurierbare Dauer (5m, 10m, 30m)"],
        },
        "cmds": ["/function extradeathban:set_30m", "/function extradeathban:set_10m", "/function extradeathban:set_5m", "/function extradeathban:unban_all"],
    },
    {
        "id": "ExtraMultitool",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "utility",
        "ns": "extramultitool",
        "desc": {
            "fr": "OmniTool coloré (Pierre à Netherite) qui s'adapte en Pioche, Hache, Pelle, Houe ou Épée avec enchants conservés.",
            "en": "Colored OmniTool (Stone to Netherite) that auto-switches to Pickaxe, Axe, Shovel, Hoe, or Sword keeping enchants.",
            "es": "OmniTool que cambia automáticamente entre Pico, Hacha, Pala, Azada y Espada conservando encantamientos.",
            "de": "OmniTool, das automatisch zwischen Spitzhacke, Axt, Schaufel, Hacke und Schwert wechselt.",
        },
        "long_desc": {
            "fr": "Outil intelligent tout-en-un s'adaptant au bloc visé (Pioche, Hache, Pelle, Houe) ou aux mobs (Épée) en gardant 100 % des enchantements et durabilité.",
            "en": "Smart all-in-one OmniTool (Stone to Netherite) transforming into Axe, Shovel, Hoe, Sword, or Pickaxe fallback while preserving durability and enchantments.",
            "es": "Herramienta inteligente todo-en-uno conservando encantamientos y durabilidad.",
            "de": "Intelligentes All-in-One-Werkzeug mit vollem Erhalt von Verzauberungen und Haltbarkeit.",
        },
        "features": {
            "fr": ["Passe en Hache sur bois, Pelle sur terre, Épée sur mobs", "Fallback automatique sur Pioche pour tous les autres blocs", "Conserve 100 % de la durabilité et des enchantements"],
            "en": ["Switches to Axe on wood, Shovel on dirt, Sword on mobs", "Pickaxe fallback on other blocks", "Preserves 100% durability and enchantments"],
            "es": ["Cambia a Hacha en madera, Pala en tierra y Espada en mobs", "Vuelve a Pico en bloques desconocidos", "Conserva durabilidad y encantamientos"],
            "de": ["Wechselt zu Axt, Schaufel, Hacke oder Schwert", "Spitzhacken-Fallback bei anderen Blöcken", "Behält Haltbarkeit und Verzauberungen"],
        },
        "cmds": ["/function extramultitool:give_stone", "/function extramultitool:give_iron", "/function extramultitool:give_diamond", "/function extramultitool:give_netherite"],
    },
    {
        "id": "ExtraEnderPocket",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "utility",
        "ns": "extraenderpocket",
        "desc": {
            "fr": "Objet Ender Pocket non-posable pour ouvrir un stockage portable partout, y compris dans le Nether et l'End.",
            "en": "Non-placeable Ender Pocket item to access portable storage anywhere, including the Nether and End.",
            "es": "Objeto Ender Pocket no colocable para abrir almacenamiento portátil en cualquier dimensión.",
            "de": "Nicht platzierbares Ender-Pocket-Item für mobilen Zugriff in Overworld, Nether und End.",
        },
        "long_desc": {
            "fr": "Objet Ender Pocket non-posable permettant d'ouvrir un stockage portable d'un clic droit dans l'Overworld, le Nether et l'End.",
            "en": "Non-placeable Ender Pocket item that opens portable Ender storage cleanly on right-click across the Overworld, Nether, and End.",
            "es": "Item no colocable que abre almacenamiento portátil con clic derecho en cualquier dimensión.",
            "de": "Nicht platzierbares Item für mobiles Ender-Inventar in jeder Dimension.",
        },
        "features": {
            "fr": ["Impossible à poser comme bloc par erreur", "Fonctionne dans l'Overworld, le Nether et l'End", "Donnable instantanément par commande"],
            "en": ["Cannot be placed as a block by accident", "Works across Overworld, Nether, and End", "Clean command distribution"],
            "es": ["No se puede colocar como bloque por error", "Funciona en Overworld, Nether y End", "Fácil de entregar"],
            "de": ["Kann nicht versehentlich platziert werden", "Funktioniert in Overworld, Nether und End", "Schnell per Befehl erhältlich"],
        },
        "cmds": ["/function extraenderpocket:give", "/function extraenderpocket:disable", "/function extraenderpocket:enable"],
    },
    {
        "id": "ExtraStackUnlocker",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "utility",
        "ns": "extrastackunlocker",
        "desc": {
            "fr": "Débloque la taille des stacks jusqu'à 64 ou 99 (perles d'ender, potions, livres enchantés, totems, etc.).",
            "en": "Unlocks stack sizes up to 64 or 99 for Ender Pearls, Potions, Enchanted Books, Totems, and more.",
            "es": "Desbloquea el tamaño de stack hasta 64 o 99 para perlas, pociones, libros encantados y tótems.",
            "de": "Erhöht Stack-Größen auf bis zu 64 oder 99 für Enderperlen, Tränke, verzauberte Bücher und Totems.",
        },
        "long_desc": {
            "fr": "Augmente la taille des stacks des perles d'ender, potions, livres enchantés et totems à 64 ou 99 avec commandes de réglage rapide.",
            "en": "Automatically unlocks max stack sizes up to 64 or 99 for Ender Pearls, Potions, Enchanted Books, Totems, and Buckets.",
            "es": "Aumenta el tamaño máximo de stack a 64 o 99 para perlas, pociones, libros y tótems.",
            "de": "Erhöht Stack-Limits für Enderperlen, Tränke, Bücher und Totems auf 64 oder 99.",
        },
        "features": {
            "fr": ["Presets rapides : 16, 64 ou 99 (max vanilla 1.20.5+)", "Appliqué automatiquement dans l'inventaire", "Fonctionne sur Ender Pearls, Potions, Totems, Seaux..."],
            "en": ["Quick presets: 16, 64, or 99 (1.20.5+ vanilla cap)", "Automatically applied in hotbar & offhand", "Works on Ender Pearls, Potions, Totems, Buckets..."],
            "es": ["Modos rápidos: 16, 64 o 99", "Se aplica automáticamente al inventario", "Funciona con perlas, pociones, tótems..."],
            "de": ["Presets: 16, 64 oder 99", "Automatisch im Inventar angewendet", "Für Enderperlen, Tränke, Totems, Eimer..."],
        },
        "cmds": ["/function extrastackunlocker:set_64", "/function extrastackunlocker:set_99", "/function extrastackunlocker:set_16"],
    },
    {
        "id": "ExtraMineableSpawner",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "utility",
        "ns": "extramineablespawner",
        "desc": {
            "fr": "Permet de miner les spawners de monstres et de les récupérer tout en conservant le mob à l'intérieur.",
            "en": "Allows mining Monster Spawners and keeping their mob type when placed back down.",
            "es": "Permite picar spawners conservando el tipo de mob al volver a colocarlos.",
            "de": "Ermöglicht das Abbauen von Spawnern unter Beibehaltung des Mob-Typs.",
        },
        "long_desc": {
            "fr": "Récupérez les spawners à la pioche en conservant fidèlement le type de mob généré lors de la repose.",
            "en": "Mine Monster Spawners with a pickaxe while preserving their exact SpawnData mob type when placed back down.",
            "es": "Recoge spawners con tu pico conservando el mob exacto que generaban.",
            "de": "Baue Monster-Spawner mit der Spitzhacke ab und behalte den exakten Mob-Typ bei.",
        },
        "features": {
            "fr": ["Conserve les données SpawnData du mob", "Fonctionne proprement à la pioche", "Compatible 1.16 à 26.2+"],
            "en": ["Preserves mob SpawnData / block entity data", "Works cleanly with pickaxes", "Supports 1.16 through 26.2+"],
            "es": ["Conserva los datos del mob", "Funciona con picos", "Compatible 1.16 a 26.2+"],
            "de": ["Behält Mob-Daten beim Abbau bei", "Funktioniert mit Spitzhacken", "Unterstützt 1.16 bis 26.2+"],
        },
        "cmds": ["/function extramineablespawner:disable", "/function extramineablespawner:enable", "/function extramineablespawner:status"],
    },
    {
        "id": "ExtraSleepAnytime",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "survival",
        "ns": "extrasleepanytime",
        "desc": {
            "fr": "Cliquez sur un lit à tout moment (même en plein jour) pour passer directement une journée complète.",
            "en": "Click a bed at any time (even during the day) to skip a full Minecraft day (+24000 ticks) and clear weather.",
            "es": "Haz clic en una cama a cualquier hora (incluso de día) para avanzar un día completo.",
            "de": "Klicke jederzeit auf ein Bett (auch tagsüber), um einen ganzen Tag (+24000 Ticks) zu überspringen.",
        },
        "long_desc": {
            "fr": "Passez directement une journée complète (+24 000 ticks) et dégagez la météo en cliquant sur un lit à n'importe quelle heure.",
            "en": "Clicking any bed—even during broad daylight—immediately advances +24,000 ticks and clears rain and thunderstorms.",
            "es": "Avanza un día completo y despeja la lluvia con solo hacer clic en una cama a cualquier hora.",
            "de": "Überspringe per Bettklick zu jeder Tageszeit einen ganzen Tag inklusive Wetterklärung.",
        },
        "features": {
            "fr": ["Passe +24000 ticks même en plein jour", "Dégage automatiquement la pluie et les orages", "Règle playersSleepingPercentage à 0"],
            "en": ["Advances +24000 ticks even during daytime", "Automatically clears rain and thunderstorms", "Sets playersSleepingPercentage to 0"],
            "es": ["Avanza +24000 ticks incluso de día", "Despeja lluvia y tormentas", "Configura playersSleepingPercentage en 0"],
            "de": ["Überspringt +24000 Ticks auch am Tag", "Klärt Regen und Gewitter", "Setzt playersSleepingPercentage auf 0"],
        },
        "cmds": ["/function extrasleepanytime:disable", "/function extrasleepanytime:enable", "/function extrasleepanytime:status"],
    },
    {
        "id": "ExtraNoLocateBar",
        "type": "datapack",
        "versions": ["v26", "v20"],
        "cat": "survival",
        "ns": "extranolocatebar",
        "desc": {
            "fr": "Désactive automatiquement la Locator Bar multijoueur ajoutée en Minecraft 1.21.6+.",
            "en": "Automatically disables the 1.21.6+ multiplayer Locator Bar by default.",
            "es": "Desactiva automáticamente la barra localizadora multijugador de la 1.21.6+.",
            "de": "Deaktiviert standardmäßig die Multiplayer-Locator-Bar ab Version 1.21.6+.",
        },
        "long_desc": {
            "fr": "Désactive la Locator Bar multijoueur 1.21.6+ par défaut pour protéger l'emplacement des joueurs sur serveur.",
            "en": "Automatically disables the 1.21.6+ multiplayer Locator Bar gamerule by default, supporting both locatorBar and locator_bar.",
            "es": "Desactiva la barra localizadora multijugador desde 1.21.6+ por defecto.",
            "de": "Deaktiviert die Multiplayer-Locator-Bar ab 1.21.6+ standardmäßig.",
        },
        "features": {
            "fr": ["Gère locatorBar et locator_bar automatiquement", "Idéal pour serveurs PvP / UHC / Survie secrète", "Réactivable à tout moment par commande"],
            "en": ["Handles both locatorBar and locator_bar gamerules", "Great for PvP, UHC, and hidden-base SMPs", "Re-enable anytime via command"],
            "es": ["Compatible con locatorBar y locator_bar", "Ideal para servidores PvP", "Reversible en cualquier momento"],
            "de": ["Unterstützt locatorBar und locator_bar", "Ideal für PvP-Server", "Jederzeit wieder aktivierbar"],
        },
        "cmds": ["/function extranolocatebar:disable", "/function extranolocatebar:enable", "/function extranolocatebar:status"],
    },
    {
        "id": "ExtraWorldHeight",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "world",
        "ns": "extraworldheight",
        "desc": {
            "fr": "Étend la hauteur de construction de Y=-2032 à Y=+2031 (4064 blocs) avec portée de pose configurable.",
            "en": "Expands Overworld build height from Y=-2032 to Y=+2031 (4064 blocks) with configurable block reach.",
            "es": "Expande el límite de construcción de Y=-2032 a Y=+2031 (4064 bloques) y añade alcance configurable.",
            "de": "Erweitert die Bauhöhe von Y=-2032 bis Y=+2031 (4064 Blöcke) mit einstellbarer Reichweite.",
        },
        "long_desc": {
            "fr": "Débloque la hauteur maximale des mondes Overworld de Y=-2032 à Y=+2031 avec commandes d'extension de portée (8, 12, 20 blocs).",
            "en": "Expands Overworld build height to vanilla datapack limits (Y=-2032 to Y=+2031) plus configurable reach commands (8, 12, 20 blocks).",
            "es": "Amplía los límites de construcción hasta Y=-2032 a Y=+2031 con alcance configurable.",
            "de": "Erweitert die Overworld-Bauhöhe auf Y=-2032 bis +2031 inklusive Baureichweite.",
        },
        "features": {
            "fr": ["Limites maximales vanilla : min_y = -2032, max = +2031", "Portée de pose de blocs réglable (8, 12, 20 blocs)", "Conçu pour les mondes 1.18 – 26.2+"],
            "en": ["Maximum vanilla dimension bounds: Y=-2032 to +2031", "Configurable block reach presets (8, 12, 20 blocks)", "Built for 1.18 – 26.2+ worlds"],
            "es": ["Límites máximos vanilla: Y=-2032 a +2031", "Alcance configurable", "Compatible 1.18 – 26.2+"],
            "de": ["Maximale Vanilla-Grenzen: Y=-2032 bis +2031", "Einstellbare Blockreichweite", "Für Welten 1.18 – 26.2+"],
        },
        "cmds": ["/function extraworldheight:reach_8", "/function extraworldheight:reach_12", "/function extraworldheight:reach_20", "/function extraworldheight:reach_default"],
    },
    {
        "id": "ExtraCraftRecipes",
        "type": "datapack",
        "versions": ["v26", "v20", "v16"],
        "cat": "world",
        "ns": "extracraftrecipes",
        "desc": {
            "fr": "Ajoute 23 recettes endgame exigeantes (Élytres, Trident, Totem, Spawner...) dans le livre de recettes.",
            "en": "Adds 23 challenging endgame recipes (Elytra, Trident, Totem, Spawner...) unlocked in the Crafting Table book.",
            "es": "Añade 23 recetas endgame difíciles (Elytra, Tridente, Tótem, Spawner...) visibles en la mesa de crafteo.",
            "de": "Fügt 23 anspruchsvolle Endgame-Rezepte (Elytra, Dreizack, Totem, Spawner...) direkt im Rezeptbuch hinzu.",
        },
        "long_desc": {
            "fr": "Ajoute 23 recettes endgame équilibrées visibles directement dans le livre de recettes de la table de craft.",
            "en": "Adds 23 balanced endgame crafting recipes unlocked automatically in the Crafting Table recipe book with visual 3×3 recipes.",
            "es": "Añade 23 recetas endgame desbloqueadas automáticamente en el libro de recetas.",
            "de": "23 anspruchsvolle Endgame-Rezepte automatisch im Werkbank-Rezeptbuch freigeschaltet.",
        },
        "features": {
            "fr": ["Déblocage automatique dans le livre de recettes", "23 recettes endgame exigeantes et équilibrées", "Visuels 3×3 complets et commande d'aide in-game"],
            "en": ["Auto-unlocked in the Crafting Table Recipe Book", "23 balanced endgame recipes", "Visual 3×3 recipe grids & in-game help command"],
            "es": ["Desbloqueadas en el libro de recetas", "23 recetas endgame equilibradas", "Incluye /function extracraftrecipes:list"],
            "de": ["Automatisch im Rezeptbuch freigeschaltet", "23 Endgame-Rezepte", "Inklusive /function extracraftrecipes:list"],
        },
        "cmds": ["/function extracraftrecipes:list", "/function extracraftrecipes:enable", "/function extracraftrecipes:disable"],
    },
]

TEXTURES = [
    {
        "id": "HyperXray",
        "name": "HyperXray",
        "slug": "hyperxray",
        "repo": "HyperXray",
        "type": "texture",
        "versions": ["v26", "v20", "v16", "v8"],
        "cat": "utility",
        "desc": {
            "fr": "X-Ray haute visibilité : minerais détourés en couleur, grottes en wireframe fin, fullbright natif et compatibilité Sodium.",
            "en": "High-visibility X-Ray with colored ore outlines, subtle cave wireframes, native fullbright, and Sodium compatibility.",
            "es": "X-Ray limpio con contornos de minerales, cuevas wireframe y compatibilidad con Sodium.",
            "de": "Klares X-Ray mit Erzkonturen, Höhlen-Wireframes und Sodium-Kompatibilität.",
        },
        "features": {
            "fr": ["Textures vanilla + bordures colorées par minerai", "Wireframe fin 0,35 px révélant les grottes et sols", "Fullbright natif (1.21.2+) + OptiFine lightmaps", "100 % compatible Sodium & Vanilla"],
            "en": ["Vanilla ore textures with 1px colored outlines", "0.35px terrain & cave wireframes", "Native light_emission (1.21.2+) + OptiFine lightmaps", "Zero core shader conflicts — works with Sodium"],
            "es": ["Texturas vanilla con bordes de color", "Wireframe para cuevas", "Fullbright nativo + Sodium"],
            "de": ["Vanilla-Texturen mit Erzumrissen", "Höhlen-Wireframes", "Natives Fullbright + Sodium"],
        },
        "cmds": ["Options → Resource Packs → Enable HyperXray (1.8 – 26.2+)"],
    },
    {
        "id": "HyperFonts",
        "name": "HyperFonts",
        "slug": "hyperfonts",
        "repo": "HyperFonts",
        "type": "texture",
        "versions": ["v26", "v20", "v16", "v8"],
        "cat": "utility",
        "desc": {
            "fr": "8 polices lissées (MinecraftHD, PvP Cyberpunk, Roboto, Arial, Handwriting...) avec symboles serveurs 4x HD.",
            "en": "8 smoothed custom fonts (MinecraftHD, Cyberpunk PvP, Roboto, Arial, Handwriting...) with 4x HD server symbols.",
            "es": "8 fuentes suavizadas y símbolos de servidor 4x HD.",
            "de": "8 geglättete Schriftarten mit 4x HD Server-Symbolen.",
        },
        "features": {
            "fr": ["8 styles inclus (MinecraftHD, PvP Cyberpunk, Roboto, Arial...)", "Symboles et émojis vanilla 4× Scale2x blanc pur", "Compatible codes couleurs serveurs (§c, §a...)", "Builds 1.8 à 26.2+"],
            "en": ["8 distinct styles (MinecraftHD, PvP, Roboto, Arial, Handwriting...)", "4x Scale2x tintable server symbols preserved", "Supports server color codes & emojis cleanly", "Modern & Legacy builds (1.8 – 26.2+)"],
            "es": ["8 estilos incluidos en AllInOne", "Símbolos vanilla 4x HD", "Versiones 1.8 hasta 26.2+"],
            "de": ["8 Stile enthalten", "4x Scale2x Server-Symbole", "Für 1.8 bis 26.2+"],
        },
        "cmds": ["Choose single font archive or AllInOne in Resource Packs"],
        "extra_html": '<div style="margin-top:20px;"><img src="../assets/hyperfonts_preview.png" alt="HyperFonts styles preview" class="craft-overview-img"></div>',
    },
    {
        "id": "HyperBetterGrass",
        "name": "HyperBetterGrass",
        "slug": "hyperbettergrass",
        "repo": "HyperBetterGrass",
        "type": "texture",
        "versions": ["v26", "v20", "v16", "v8"],
        "cat": "world",
        "desc": {
            "fr": "Style Fast Better Grass étendu à l'Overworld et au Nether (Nylium Crimson/Warped) avec textures 100 % vanilla.",
            "en": "Fast Better Grass style extended across Overworld blocks and Nether Nylium using pure vanilla textures.",
            "es": "Estilo Fast Better Grass extendido al Overworld y Nether usando texturas vanilla.",
            "de": "Fast-Better-Grass-Stil für Overworld und Nether-Nylium mit Vanilla-Texturen.",
        },
        "features": {
            "fr": ["Textures 100 % vanilla héritées automatiquement", "Overworld : Grass, Neige, Podzol, Mycélium, Path & Farmland", "Nether : Crimson Nylium & Warped Nylium", "Zero impact FPS"],
            "en": ["Pure vanilla textures — inherits underlying resource packs", "Overworld + Nether Crimson & Warped Nylium covered", "High FPS on Vanilla, Sodium, OptiFine & Forge"],
            "es": ["Compatible con cualquier pack debajo", "Overworld y Nylium del Nether", "Máximo rendimiento"],
            "de": ["Reine Vanilla-Texturen", "Overworld + Nether Nylium", "Volle FPS"],
        },
        "cmds": ["Place HyperBetterGrass ABOVE other resource packs"],
    },
]

BEDROCK_PLANNED = [
    {
        "id": "ExtraSurvivalBedrock",
        "name": "ExtraSurvival Addon (Bedrock)",
        "type": "bedrock",
        "cat": "survival",
        "versions": ["bedrock"],
        "icon": "ExtraHyperSurvival.png",
        "desc": {
            "fr": "Adaptation à venir des mécaniques ExtraSurvival pour Minecraft Bedrock Edition (.mcaddon).",
            "en": "Upcoming Bedrock Edition adaptation of ExtraSurvival gameplay mechanics (.mcaddon).",
            "es": "Próxima adaptación para Minecraft Bedrock Edition (.mcaddon).",
            "de": "Kommende Bedrock-Edition-Adaption von ExtraSurvival (.mcaddon).",
        },
    },
    {
        "id": "HyperXrayBedrock",
        "name": "HyperXray Bedrock",
        "type": "bedrock",
        "cat": "utility",
        "versions": ["bedrock"],
        "icon": "HyperXray.png",
        "desc": {
            "fr": "Version .mcpack prévue de HyperXray pour Minecraft Bedrock Windows, Mobile et Consoles.",
            "en": "Planned .mcpack release of HyperXray for Minecraft Bedrock Windows & Mobile.",
            "es": "Próxima versión .mcpack de HyperXray para Bedrock Edition.",
            "de": "Geplante .mcpack-Version von HyperXray für Bedrock Edition.",
        },
    },
    {
        "id": "HyperBetterGrassBedrock",
        "name": "HyperBetterGrass Bedrock",
        "type": "bedrock",
        "cat": "world",
        "versions": ["bedrock"],
        "icon": "HyperBetterGrass.png",
        "desc": {
            "fr": "Version .mcpack prévue étendant la texture d'herbe et de Nylium sur Bedrock Edition.",
            "en": "Planned .mcpack extending seamless grass and Nylium textures on Bedrock Edition.",
            "es": "Próxima versión .mcpack para hierba continua en Bedrock Edition.",
            "de": "Geplantes .mcpack für nahtloses Gras in der Bedrock Edition.",
        },
    },
]


# ============================================================================
# 2. CLEAN MARKDOWN -> HTML RENDERER FOR FULL README EMBEDDING
# ============================================================================

def _inline_md(txt: str) -> str:
    txt = html.escape(txt)
    txt = re.sub(r"`([^`]+)`", r'<code class="inline-code">\1</code>', txt)
    txt = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", txt)
    txt = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", txt)
    txt = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener noreferrer" class="md-link">\1</a>', txt)
    return txt


def md_to_html(md_text: str, pack_id: str) -> str:
    lines = md_text.splitlines()
    out = []
    i = 0
    in_code = False
    in_list = None
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()

        # Skip redundant top H1 & pack icon image
        if i < 5 and (s.startswith("# ") or s.startswith("![") and "icon.png" in s):
            i += 1
            continue

        if s.startswith("```"):
            if in_list:
                out.append(f"</{in_list}>")
                in_list = None
            if not in_code:
                in_code = True
                out.append('<pre class="cmd-code">')
            else:
                in_code = False
                out.append("</pre>")
            i += 1
            continue

        if in_code:
            out.append(html.escape(raw))
            i += 1
            continue

        # Image line
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m_img:
            if in_list:
                out.append(f"</{in_list}>")
                in_list = None
            alt = html.escape(m_img.group(1))
            src = m_img.group(2)
            if src.startswith("./images/"):
                src = "../assets/crafts/" + src[len("./images/"):]
            elif src == "./preview.png" and pack_id == "HyperFonts":
                src = "../assets/hyperfonts_preview.png"
            else:
                i += 1
                continue
            if pack_id == "ExtraCraftRecipes" and src.endswith("crafts_overview.png"):
                out.append(f'<img src="{src}" alt="{alt}" class="craft-overview-img">')
            elif pack_id == "ExtraCraftRecipes":
                out.append(f'<img src="{src}" alt="{alt}" class="craft-inline-img">')
            else:
                out.append(f'<img src="{src}" alt="{alt}" class="craft-overview-img">')
            i += 1
            continue

        # Table block
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?$", lines[i + 1].strip()):
            if in_list:
                out.append(f"</{in_list}>")
                in_list = None
            headers = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cols = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cols)
                i += 1
            th = "".join(f"<th>{_inline_md(h)}</th>" for h in headers)
            tb = "".join("<tr>" + "".join(f"<td>{_inline_md(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="table-scroll"><table class="mc-table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
            continue

        if not s:
            if in_list:
                out.append(f"</{in_list}>")
                in_list = None
            i += 1
            continue

        if s.startswith("### "):
            if in_list:
                out.append(f"</{in_list}>")
                in_list = None
            out.append(f"<h3>{_inline_md(s[4:])}</h3>")
        elif s.startswith("## "):
            if in_list:
                out.append(f"</{in_list}>")
                in_list = None
            out.append(f"<h2>{_inline_md(s[3:])}</h2>")
        elif s.startswith("- "):
            if in_list != "ul":
                if in_list:
                    out.append(f"</{in_list}>")
                out.append("<ul>")
                in_list = "ul"
            out.append(f"<li>{_inline_md(s[2:])}</li>")
        elif re.match(r"^\d+\.\s+", s):
            if in_list != "ol":
                if in_list:
                    out.append(f"</{in_list}>")
                out.append("<ol>")
                in_list = "ol"
            item_txt = re.sub(r"^\d+\.\s+", "", s)
            out.append(f"<li>{_inline_md(item_txt)}</li>")
        else:
            if in_list:
                out.append(f"</{in_list}>")
                in_list = None
            out.append(f"<p>{_inline_md(s)}</p>")
        i += 1

    if in_list:
        out.append(f"</{in_list}>")
    if in_code:
        out.append("</pre>")
    return "\n".join(out)


def load_readme_html(item: dict) -> str:
    pid = item["id"]
    if item["type"] == "texture":
        p = WS_ROOT / item["repo"] / "README.md"
    else:
        p = WS_ROOT / "Datapacks" / pid / "README.md"
    if not p.exists():
        return ""
    return md_to_html(p.read_text(encoding="utf-8"), pid)


# ============================================================================
# 3. CSS (SOLID MATTE CHARCOAL / LIGHT, NO GRID, MOBILE READY, SPLIT BUTTON)
# ============================================================================

CSS = """
:root {
  --bg: #141517;
  --hero-bg: #1a1c1f;
  --surface: #1e2024;
  --surface-2: #272a2f;
  --header-bg: #181a1d;
  --border: #32363e;
  --text: #f0f2f5;
  --muted: #9fa6b2;
  --mc-green: #3c8527;
  --mc-green-hi: #52a535;
  --mc-green-lo: #285d19;
  --badge-bg: #2a2e35;
}
[data-theme="light"] {
  --bg: #f3f2ee;
  --hero-bg: #e7e5df;
  --surface: #ffffff;
  --surface-2: #eceae4;
  --header-bg: #faf9f6;
  --border: #d2cfc8;
  --text: #181a1d;
  --muted: #565c66;
  --badge-bg: #e2dfd8;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: "Segoe UI", "Noto Sans", system-ui, -apple-system, sans-serif;
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.55;
}
a { color: inherit; text-decoration: none; }
.container { max-width: 1320px; margin: 0 auto; padding: 0 24px; }

/* Header (NO site icon, search bar -> search.html) */
.site-header {
  position: sticky; top: 0; z-index: 60;
  background: var(--header-bg);
  border-bottom: 1px solid var(--border);
}
.header-inner {
  display: flex; align-items: center; justify-content: space-between;
  gap: 16px; min-height: 68px; flex-wrap: wrap; padding: 8px 0;
}
.brand {
  font-weight: 900; font-size: 1.3rem; letter-spacing: 0.09em; text-transform: uppercase;
}
.header-search {
  display: flex; align-items: center; gap: 8px; flex: 1; max-width: 560px; min-width: 220px;
}
.search-input-wrap { position: relative; flex: 1; }
.search-input-wrap svg {
  position: absolute; left: 12px; top: 50%; transform: translateY(-50%);
  width: 16px; height: 16px; color: var(--muted); pointer-events: none;
}
.search-input {
  width: 100%; background: var(--surface-2); color: var(--text);
  border: 1px solid var(--border); border-radius: 8px;
  padding: 10px 14px 10px 38px; font-size: 0.94rem;
}
.search-input:focus { outline: 2px solid var(--mc-green-hi); border-color: transparent; }

/* Buttons */
.mc-btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 11px 20px; font-weight: 800; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.04em;
  background: var(--mc-green); color: #ffffff;
  border-top: 2px solid var(--mc-green-hi);
  border-left: 2px solid var(--mc-green-hi);
  border-right: 2px solid var(--mc-green-lo);
  border-bottom: 3px solid var(--mc-green-lo);
  border-radius: 5px; cursor: pointer;
  transition: transform 0.12s ease, background 0.12s ease;
}
.mc-btn:hover { background: #479b2f; transform: translateY(-1px); }
.mc-btn:active { transform: translateY(1px); }
.mc-btn-secondary {
  background: var(--surface-2); color: var(--text);
  border: 1px solid var(--border); border-bottom: 3px solid var(--border);
}
.mc-btn-secondary:hover { background: var(--border); }
.btn-filter-toggle {
  display: inline-flex; align-items: center; gap: 8px;
  background: var(--surface); color: var(--text); border: 1px solid var(--border);
  border-radius: 8px; padding: 10px 16px; font-weight: 700; font-size: 0.92rem; cursor: pointer;
  white-space: nowrap;
}
.btn-filter-toggle svg { width: 16px; height: 16px; }
.btn-filter-toggle:hover, .btn-filter-toggle.open { border-color: var(--mc-green-hi); color: var(--mc-green-hi); }

/* Large Spacious Hero (NO grid, NO animation) */
.hero {
  background-color: var(--hero-bg);
  border-bottom: 1px solid var(--border);
  padding: 76px 0 64px;
}
.hero h1 {
  font-size: clamp(2.1rem, 4.5vw, 3.4rem);
  margin: 0 0 14px; line-height: 1.08; font-weight: 900; max-width: 820px;
}
.hero p { max-width: 680px; color: var(--muted); font-size: 1.12rem; margin: 0 0 28px; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 12px; }

/* Search + Filter Popover Bar */
.section { padding: 48px 0; }
.section-head { margin-bottom: 22px; }
.section-head h2 { margin: 0 0 6px; font-size: 1.75rem; font-weight: 800; }
.section-head p { margin: 0; color: var(--muted); }

.search-panel-wrap { margin-bottom: 28px; }
.controls-row {
  display: flex; gap: 10px; align-items: center; flex-wrap: wrap;
}
.controls-row .search-input-wrap { flex: 1; min-width: 240px; }
.controls-row .search-input { padding: 13px 16px 13px 40px; font-size: 1rem; background: var(--surface); }

.filter-drawer {
  display: none; margin-top: 12px;
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 18px;
}
.filter-drawer.open { display: block; }
.filter-groups { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 18px; }
.filter-group-title { font-size: 0.8rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); margin-bottom: 10px; }
.filter-pills { display: flex; flex-wrap: wrap; gap: 7px; }
.pill {
  display: inline-flex; align-items: center; gap: 6px;
  background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
  border-radius: 7px; padding: 7px 11px; font-weight: 700; font-size: 0.84rem; cursor: pointer;
}
.pill svg { width: 14px; height: 14px; flex-shrink: 0; }
.pill:hover { color: var(--text); border-color: var(--muted); }
.pill.active { background: var(--mc-green); border-color: var(--mc-green-hi); color: #ffffff; }

/* Cards Grid */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 20px; }
.card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 20px; display: flex; flex-direction: column; gap: 14px;
  transition: transform 0.14s ease, border-color 0.14s ease;
}
.card:hover { transform: translateY(-2px); border-color: var(--mc-green-hi); }
.card-head { display: flex; align-items: center; gap: 14px; }
.card-head img { width: 58px; height: 58px; border-radius: 10px; flex-shrink: 0; }
.card-head h3 { margin: 0; font-size: 1.15rem; font-weight: 800; }
.badge-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }
.tag-chip {
  font-size: 0.72rem; font-weight: 700; padding: 2px 8px; border-radius: 5px;
  background: var(--badge-bg); color: var(--muted);
}
.tag-chip.soon { color: var(--mc-green-hi); }
.card p { margin: 0; color: var(--muted); font-size: 0.93rem; flex: 1; }
.card-actions .mc-btn { width: 100%; padding: 10px 14px; font-size: 0.88rem; }
.empty-state {
  display: none; text-align: center; padding: 36px 20px;
  background: var(--surface); border: 1px dashed var(--border); border-radius: 10px;
  color: var(--muted); font-weight: 600;
}

/* Split Download Dropdown on Product Page */
.split-dl { position: relative; display: inline-flex; align-items: stretch; }
.split-main { border-top-right-radius: 0; border-bottom-right-radius: 0; }
.split-arrow {
  border-top-left-radius: 0; border-bottom-left-radius: 0;
  border-left: 1px solid rgba(255,255,255,0.22);
  padding: 11px 13px;
}
.split-menu {
  display: none; position: absolute; right: 0; top: calc(100% + 6px); z-index: 40;
  min-width: 255px; background: var(--surface); border: 1px solid var(--border);
  border-radius: 8px; padding: 6px; box-shadow: 0 14px 28px rgba(0,0,0,0.32);
}
.split-menu.open { display: flex; flex-direction: column; gap: 4px; }
.split-menu a, .split-menu span {
  display: flex; align-items: center; justify-content: space-between;
  padding: 9px 12px; border-radius: 6px; font-size: 0.88rem; font-weight: 700;
}
.split-menu a:hover { background: var(--surface-2); color: var(--mc-green-hi); }
.split-menu .soon-item { color: var(--muted); opacity: 0.72; cursor: default; font-size: 0.82rem; }

/* Product Page Layout */
.pack-hero { padding: 40px 0; border-bottom: 1px solid var(--border); background: var(--hero-bg); }
.pack-hero-inner { display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap; }
.pack-title-row { display: flex; align-items: center; gap: 22px; }
.pack-title-row img { width: 92px; height: 92px; border-radius: 14px; flex-shrink: 0; }
.pack-title-row h1 { margin: 0; font-size: clamp(1.7rem, 3.2vw, 2.5rem); font-weight: 900; }
.pack-tagline { margin: 6px 0 0; color: var(--muted); font-size: 1rem; max-width: 650px; }
.pack-cta-right { display: flex; flex-direction: column; align-items: flex-end; gap: 8px; }

.detail-grid { display: grid; grid-template-columns: 2.25fr 1fr; gap: 24px; margin-top: 28px; }
.panel { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 26px; margin-bottom: 20px; }
.panel h2 { margin-top: 0; font-size: 1.28rem; font-weight: 800; border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-bottom: 16px; }
.readme-body h2 { margin-top: 22px; font-size: 1.2rem; border-bottom: 1px solid var(--border); padding-bottom: 6px; }
.readme-body h3 { margin-top: 18px; font-size: 1.05rem; }
.readme-body ul, .readme-body ol { padding-left: 22px; line-height: 1.75; }
.readme-body p { line-height: 1.65; }
.inline-code { background: var(--surface-2); padding: 2px 6px; border-radius: 4px; font-family: Consolas, monospace; font-size: 0.88em; color: var(--mc-green-hi); }
[data-theme="light"] .inline-code { color: #246813; }
.cmd-list { display: flex; flex-direction: column; gap: 8px; }
.cmd-code {
  display: block; background: var(--surface-2); border: 1px solid var(--border);
  padding: 10px 14px; border-radius: 6px; font-family: Consolas, monospace;
  font-size: 0.9rem; color: var(--mc-green-hi); overflow-x: auto;
}
[data-theme="light"] .cmd-code { color: #246813; }
.table-scroll { overflow-x: auto; width: 100%; margin-top: 12px; }
.mc-table { width: 100%; border-collapse: collapse; font-size: 0.9rem; min-width: 420px; }
.mc-table th, .mc-table td { border: 1px solid var(--border); padding: 9px 12px; text-align: left; }
.mc-table th { background: var(--surface-2); font-weight: 800; }
.craft-overview-img { width: 100%; border-radius: 8px; border: 1px solid var(--border); margin: 14px 0; }
.craft-inline-img { width: 100%; max-width: 300px; border-radius: 6px; border: 1px solid var(--border); margin: 8px 0 14px; display: block; }
.craft-grid-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(185px, 1fr)); gap: 12px; }
.craft-grid-cards img { width: 100%; border-radius: 6px; border: 1px solid var(--border); }
.info-kv { display: flex; justify-content: space-between; gap: 12px; padding: 9px 0; border-bottom: 1px solid var(--border); font-size: 0.9rem; }
.info-kv:last-child { border-bottom: none; }
.info-k { color: var(--muted); font-weight: 600; }
.info-v { font-weight: 700; text-align: right; }

/* Rich Author Footer (Bio, Social Pictograms, System Theme & Auto Language) */
.site-footer {
  border-top: 1px solid var(--border);
  background: var(--surface);
  padding: 40px 0 28px;
  color: var(--muted);
  margin-top: 56px;
}
.footer-top {
  display: grid; grid-template-columns: 1.2fr 1fr; gap: 28px;
  padding-bottom: 24px; border-bottom: 1px solid var(--border);
}
.footer-author h3 { margin: 0 0 8px; color: var(--text); font-size: 1.15rem; font-weight: 900; }
.footer-author p { margin: 0; font-size: 0.92rem; max-width: 520px; line-height: 1.6; }
.social-links { display: flex; flex-wrap: wrap; gap: 8px; align-content: flex-start; }
.social-chip {
  display: inline-flex; align-items: center; gap: 7px;
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 7px; padding: 8px 12px; font-size: 0.84rem; font-weight: 700;
  transition: border-color 0.14s ease, color 0.14s ease;
}
.social-chip svg { width: 15px; height: 15px; flex-shrink: 0; }
.social-chip:hover { border-color: var(--mc-green-hi); color: var(--mc-green-hi); }

.footer-bottom {
  display: flex; align-items: center; justify-content: space-between;
  gap: 16px; flex-wrap: wrap; padding-top: 20px; font-size: 0.86rem;
}
.footer-controls { display: flex; flex-wrap: wrap; gap: 14px; align-items: center; }
.ctrl-group { display: inline-flex; align-items: center; gap: 7px; }
.ctrl-select {
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 6px; padding: 6px 10px; font-weight: 600; font-size: 0.84rem; cursor: pointer;
}

/* Mobile Adaptation */
@media (max-width: 860px) {
  .detail-grid, .footer-top { grid-template-columns: 1fr; }
  .pack-cta-right { align-items: flex-start; }
  .split-menu { left: 0; right: auto; }
}
@media (max-width: 560px) {
  .container { padding: 0 15px; }
  .header-inner { gap: 10px; }
  .header-search { max-width: 100%; width: 100%; }
  .hero { padding: 48px 0 42px; }
  .grid { grid-template-columns: 1fr; }
  .pack-title-row { flex-direction: column; align-items: flex-start; gap: 14px; }
  .split-dl, .split-main { width: 100%; }
}
"""


def _catalog_items() -> list[dict]:
    items = []
    for p in PACKS:
        items.append({
            "id": p["id"],
            "name": p["id"],
            "type": "datapack",
            "cat": p["cat"],
            "versions": p["versions"],
            "icon": f"{p['id']}.png",
            "url": f"./packs/{p['id'].lower()}.html",
            "desc": p["desc"],
            "search": " ".join([p["id"], "datapack", p["cat"]] + p["versions"] + [p["desc"][l] for l in p["desc"]]),
            "soon": False,
        })
    for t in TEXTURES:
        items.append({
            "id": t["id"],
            "name": t["name"],
            "type": "texture",
            "cat": t["cat"],
            "versions": t["versions"],
            "icon": f"{t['id']}.png",
            "url": f"./textures/{t['slug']}.html",
            "desc": t["desc"],
            "search": " ".join([t["name"], "texture resource", t["cat"]] + t["versions"] + [t["desc"][l] for l in t["desc"]]),
            "soon": False,
        })
    for b in BEDROCK_PLANNED:
        items.append({
            "id": b["id"],
            "name": b["name"],
            "type": "bedrock",
            "cat": b["cat"],
            "versions": b["versions"],
            "icon": b["icon"],
            "url": "#bedrock",
            "desc": b["desc"],
            "search": " ".join([b["name"], "bedrock mcaddon mcpack", b["cat"]] + [b["desc"][l] for l in b["desc"]]),
            "soon": True,
        })
    return items


def build_data_js() -> str:
    payload = {
        "ui": UI_I18N,
        "packs": PACKS,
        "textures": TEXTURES,
        "catalog": _catalog_items(),
    }
    return f"window.EXTRASURVIVAL_DATA = {json.dumps(payload, ensure_ascii=False)};"


APP_JS = r"""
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
"""


def render_header(prefix: str) -> str:
    return f"""
<header class="site-header">
  <div class="container header-inner">
    <a href="{prefix}index.html" class="brand">EXTRASURVIVAL</a>
    <form class="header-search" action="{prefix}search.html" method="get" role="search">
      <div class="search-input-wrap">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
        <input class="search-input" type="search" name="q" data-i18n-placeholder="nav_search_placeholder" placeholder="Search ExtraSurvival..." aria-label="Search">
      </div>
      <a href="{prefix}search.html" class="btn-filter-toggle">
        {SVGS['filter']}<span data-i18n="nav_filters">Filters</span>
      </a>
    </form>
  </div>
</header>"""


def render_footer() -> str:
    socials = [
        ("Instagram", "https://www.instagram.com/pinou007/", SVGS["instagram"]),
        ("TikTok", "https://www.tiktok.com/@pinou007yt", SVGS["tiktok"]),
        ("Discord (@pinou007)", "https://discord.gg/Y3w3tBsqE6", SVGS["discord"]),
        ("Itch.io", "https://pinou007.itch.io/", SVGS["itch"]),
        ("Spotify", "https://open.spotify.com/user/lapinou2007", SVGS["spotify"]),
        ("GitHub", "https://github.com/Pinou007", SVGS["github"]),
        ("contact@pinou007.fr", "mailto:contact@pinou007.fr", SVGS["email"]),
    ]
    social_html = "".join(
        f'<a class="social-chip" href="{url}" target="_blank" rel="noopener noreferrer">{icon}<span>{label}</span></a>'
        for label, url, icon in socials
    )
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-author">
        <h3>Pinou007</h3>
        <p data-i18n="author_bio">Indie developer &amp; Minecraft creator behind ExtraSurvival datapacks, Hyper resource packs, and upcoming Bedrock addons.</p>
      </div>
      <div class="social-links">
        {social_html}
      </div>
    </div>
    <div class="footer-bottom">
      <p data-i18n="footer_note" style="margin:0;">ExtraSurvival • Built by Pinou007 for Minecraft Java &amp; Bedrock Edition. Not affiliated with Mojang or Microsoft.</p>
      <div class="footer-controls">
        <label class="ctrl-group">
          <span data-i18n="theme_label" style="font-weight:700;">Theme</span>
          <select id="theme-select" class="ctrl-select" aria-label="Theme preference">
            <option value="system" data-i18n="theme_auto">Auto (System)</option>
            <option value="light" data-i18n="theme_light">Light</option>
            <option value="dark" data-i18n="theme_dark">Dark</option>
          </select>
        </label>
        <label class="ctrl-group">
          <span data-i18n="lang_label" style="font-weight:700;">Language</span>
          <select id="lang-select" class="ctrl-select" aria-label="Language">
            <option value="auto" data-i18n="lang_auto">Auto (Browser)</option>
            <option value="fr">Français</option>
            <option value="en">English</option>
            <option value="es">Español</option>
            <option value="de">Deutsch</option>
          </select>
        </label>
      </div>
    </div>
  </div>
</footer>"""


def render_filter_controls(show_type: bool = True) -> str:
    type_html = ""
    if show_type:
        type_html = f"""
        <div>
          <div class="filter-group-title" data-i18n="filter_type_label">Content Type</div>
          <div class="filter-pills">
            <button type="button" class="pill active" data-type-filter="all">{SVGS['all']}<span data-i18n="type_all">All</span></button>
            <button type="button" class="pill" data-type-filter="datapack">{SVGS['datapack']}<span data-i18n="type_datapack">Datapacks</span></button>
            <button type="button" class="pill" data-type-filter="texture">{SVGS['texture']}<span data-i18n="type_texture">Texture Packs</span></button>
            <button type="button" class="pill" data-type-filter="bedrock">{SVGS['bedrock']}<span data-i18n="type_bedrock">Bedrock Addons</span></button>
            <button type="button" class="pill" data-type-filter="plugin">{SVGS['plugin']}<span data-i18n="type_plugin">Plugins</span></button>
            <button type="button" class="pill" data-type-filter="mod">{SVGS['mod']}<span data-i18n="type_mod">Mods</span></button>
          </div>
        </div>"""

    return f"""
    <div class="search-panel-wrap">
      <div class="controls-row">
        <div class="search-input-wrap">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
          <input id="pack-search" class="search-input" type="search" data-i18n-placeholder="search_placeholder" placeholder="Search a pack, item, or version..." aria-label="Filter items">
        </div>
        <button id="filter-toggle" type="button" class="btn-filter-toggle">
          {SVGS['filter']}<span data-i18n="filter_btn">Filters</span><span>▾</span>
        </button>
      </div>
      <div id="filter-drawer" class="filter-drawer">
        <div class="filter-groups">
          {type_html}
          <div>
            <div class="filter-group-title" data-i18n="filter_ver_label">Minecraft Version</div>
            <div class="filter-pills">
              <button type="button" class="pill active" data-ver-filter="all" data-i18n="ver_all">All Versions</button>
              <button type="button" class="pill" data-ver-filter="v26">1.21.11 – 26.2+</button>
              <button type="button" class="pill" data-ver-filter="v20">1.20.2 – 1.21.10</button>
              <button type="button" class="pill" data-ver-filter="v16">1.16 – 1.20.1</button>
              <button type="button" class="pill" data-ver-filter="v8">1.8 – 1.15.2</button>
              <button type="button" class="pill" data-ver-filter="bedrock">Bedrock</button>
            </div>
          </div>
          <div>
            <div class="filter-group-title" data-i18n="filter_cat_label">Category</div>
            <div class="filter-pills">
              <button type="button" class="pill active" data-cat-filter="all">{SVGS['all']}<span data-i18n="filter_all">All</span></button>
              <button type="button" class="pill" data-cat-filter="survival">{SVGS['survival']}<span data-i18n="filter_survival">Survival</span></button>
              <button type="button" class="pill" data-cat-filter="combat">{SVGS['combat']}<span data-i18n="filter_combat">Combat</span></button>
              <button type="button" class="pill" data-cat-filter="drops">{SVGS['drops']}<span data-i18n="filter_drops">Drops &amp; Loot</span></button>
              <button type="button" class="pill" data-cat-filter="utility">{SVGS['utility']}<span data-i18n="filter_utility">Utility</span></button>
              <button type="button" class="pill" data-cat-filter="world">{SVGS['world']}<span data-i18n="filter_world">World &amp; Crafting</span></button>
            </div>
          </div>
        </div>
      </div>
    </div>"""


def render_card(c: dict) -> str:
    vers_str = ",".join(c["versions"])
    if c["soon"]:
        ver_chip = '<span class="tag-chip">Bedrock Edition</span><span class="tag-chip soon" data-i18n="btn_coming_soon">Coming Soon</span>'
        btn = '<span class="mc-btn mc-btn-secondary" style="cursor:default;opacity:0.78;" data-i18n="btn_coming_soon">Coming Soon</span>'
    elif c["type"] == "texture":
        ver_chip = '<span class="tag-chip">Resource Pack</span><span class="tag-chip">1.8 – 26.2+</span>'
        btn = f'<a class="mc-btn" href="{c["url"]}" data-i18n="btn_card_download">Download</a>'
    else:
        ver_chip = '<span class="tag-chip">Datapack</span><span class="tag-chip">1.16 – 26.2+</span>'
        btn = f'<a class="mc-btn" href="{c["url"]}" data-i18n="btn_card_download">Download</a>'

    return f"""
    <article class="card filterable-card" data-type="{c['type']}" data-cat="{c['cat']}" data-vers="{vers_str}" data-search="{html.escape(c['search'])}">
      <div class="card-head">
        <img src="./assets/icons/{c['icon']}" alt="{html.escape(c['name'])}">
        <div>
          <h3><a href="{c['url']}">{html.escape(c['name'])}</a></h3>
          <div class="badge-row">{ver_chip}</div>
        </div>
      </div>
      <p data-item-desc="{c['id']}">{html.escape(c['desc']['en'])}</p>
      <div class="card-actions">{btn}</div>
    </article>"""


def build_index_html() -> str:
    catalog = _catalog_items()
    dp_cards = "".join(render_card(c) for c in catalog if c["type"] == "datapack")
    tx_cards = "".join(render_card(c) for c in catalog if c["type"] == "texture")
    bd_cards = "".join(render_card(c) for c in catalog if c["type"] == "bedrock")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ExtraSurvival — Minecraft Datapacks &amp; Resource Packs</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
{render_header("./")}
<main>
  <section class="hero">
    <div class="container">
      <h1 data-i18n="hero_title">UPGRADE YOUR MINECRAFT SURVIVAL</h1>
      <p data-i18n="hero_sub">17 modular datapacks and 3 visual packs, lightweight and multiplayer-ready.</p>
      <div class="hero-actions">
        <a href="#datapacks" class="mc-btn" data-i18n="hero_cta">Browse Datapacks</a>
        <a href="#textures" class="mc-btn mc-btn-secondary" data-i18n="hero_textures">Texture Packs</a>
        <a href="#bedrock" class="mc-btn mc-btn-secondary" data-i18n="hero_bedrock">Bedrock (Soon)</a>
      </div>
    </div>
  </section>

  <section id="datapacks" class="section container" data-section-grid>
    <div class="section-head">
      <h2 data-i18n="dp_title">Java Edition Datapacks</h2>
      <p data-i18n="dp_sub">17 conflict-free modular packs with automatic overlays from 1.16 to 26.2+.</p>
    </div>
    {render_filter_controls(show_type=True)}
    <div class="grid">{dp_cards}</div>
    <div class="empty-state" data-i18n="no_results" style="margin-top:16px;">No packs match the active filters.</div>
  </section>

  <section id="textures" class="section container" data-section-grid>
    <div class="section-head">
      <h2 data-i18n="textures_title">Hyper Texture Packs</h2>
      <p data-i18n="textures_sub">High-visibility companion resource packs for Minecraft Java Edition.</p>
    </div>
    <div class="grid">{tx_cards}</div>
    <div class="empty-state" data-i18n="no_results" style="margin-top:16px;">No packs match the active filters.</div>
  </section>

  <section id="bedrock" class="section container" data-section-grid>
    <div class="section-head">
      <h2 data-i18n="bedrock_title">Minecraft Bedrock &amp; Addons</h2>
      <p data-i18n="bedrock_sub">Dedicated hub ready for upcoming Bedrock .mcaddon and .mcpack releases.</p>
    </div>
    <div class="grid">{bd_cards}</div>
    <div class="empty-state" data-i18n="no_results" style="margin-top:16px;">No packs match the active filters.</div>
  </section>
</main>
{render_footer()}
<script src="./data.js"></script>
<script src="./app.js"></script>
</body>
</html>"""


def build_search_html() -> str:
    catalog = _catalog_items()
    all_cards = "".join(render_card(c) for c in catalog)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Search — ExtraSurvival</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
{render_header("./")}
<main class="section container">
  <a href="./index.html" data-i18n="back_home" style="color:var(--mc-green-hi);font-weight:700;display:inline-block;margin-bottom:14px;">← Back to home</a>
  <div class="section-head" style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:12px;">
    <div>
      <h1 style="margin:0 0 6px;font-size:2rem;font-weight:900;" data-i18n="search_title">Search &amp; Filters</h1>
      <p data-i18n="search_sub" style="margin:0;color:var(--muted);">Filter by format, version, or category.</p>
    </div>
    <div style="font-weight:800;color:var(--muted);"><span id="results-num">{len(catalog)}</span> <span data-i18n="results_count">results</span></div>
  </div>
  {render_filter_controls(show_type=True)}
  <div class="grid">{all_cards}</div>
  <div id="global-empty" class="empty-state" data-i18n="no_results" style="margin-top:16px;">No packs match the active filters.</div>
</main>
{render_footer()}
<script src="./data.js"></script>
<script src="./app.js"></script>
</body>
</html>"""


def _build_product_page(item: dict, kind: str) -> str:
    is_tex = kind == "texture"
    slug_cf = item["slug"] if is_tex else item["id"].lower()
    cf_url = (
        f"https://www.curseforge.com/minecraft/texture-packs/{slug_cf}"
        if is_tex
        else f"https://www.curseforge.com/minecraft/data-packs/{slug_cf}"
    )
    mr_url = (
        f"https://modrinth.com/resourcepack/{slug_cf}"
        if is_tex
        else f"https://modrinth.com/datapack/{slug_cf}"
    )
    gh_url = (
        f"https://github.com/Pinou007/{item['repo']}/releases/latest"
        if is_tex
        else "https://github.com/Pinou007/ExtraSurvival/releases/latest"
    )

    title = item["name"] if is_tex else item["id"]
    ver_label = "1.8 – 26.2+" if is_tex else "1.16 – 26.2+"
    compat_key = "compat_tex_text" if is_tex else "compat_text"
    install_h_key = "tex_install_h" if is_tex else "install_h"
    fmt_label = "Resource Pack (.zip)" if is_tex else "Datapack (.zip)"
    cmds_html = "".join(f'<code class="cmd-code">{html.escape(c)}</code>' for c in item["cmds"])
    feat_html = "".join(f"<li>{html.escape(f)}</li>" for f in item["features"]["en"])
    readme_html = load_readme_html(item)

    split_download = f"""
    <div class="split-dl" data-split-dl>
      <a href="{cf_url}" target="_blank" rel="noopener noreferrer" class="mc-btn split-main" data-i18n="btn_download_cf">Download on CurseForge</a>
      <button type="button" class="mc-btn split-arrow" aria-haspopup="true" aria-expanded="false" aria-label="More download mirrors">▾</button>
      <div class="split-menu" role="menu">
        <a href="{cf_url}" target="_blank" rel="noopener noreferrer" role="menuitem"><span data-i18n="opt_curseforge">Download on CurseForge</span></a>
        <a href="{mr_url}" target="_blank" rel="noopener noreferrer" role="menuitem"><span data-i18n="opt_modrinth">Download on Modrinth</span></a>
        <a href="{gh_url}" target="_blank" rel="noopener noreferrer" role="menuitem"><span data-i18n="opt_github">Download on GitHub</span></a>
        <span class="soon-item" data-i18n="opt_bedrock">Bedrock Addon (.mcaddon) — Coming Soon</span>
      </div>
    </div>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — ExtraSurvival</title>
  <link rel="stylesheet" href="../styles.css">
</head>
<body>
{render_header("../")}
<div id="pack-detail-root" data-pack-id="{item['id']}" data-pack-kind="{kind}">
  <section class="pack-hero">
    <div class="container">
      <a href="../index.html" data-i18n="back_home" style="color:var(--mc-green-hi);font-weight:700;display:inline-block;margin-bottom:14px;">← Back to home</a>
      <div class="pack-hero-inner">
        <div class="pack-title-row">
          <img src="../assets/icons/{item['id']}.png" alt="{title}">
          <div>
            <h1>{title}</h1>
            <p id="detail-desc" class="pack-tagline">{html.escape(item['desc']['en'])}</p>
          </div>
        </div>
        <div class="pack-cta-right">
          {split_download}
          <span class="tag-chip">{fmt_label} • {ver_label}</span>
        </div>
      </div>
    </div>
  </section>

  <main class="container detail-grid">
    <div>
      <section class="panel">
        <h2 data-i18n="overview_h">Documentation &amp; README</h2>
        <div class="readme-body">
          {readme_html}
        </div>
        {item.get("extra_html", "")}
        {item.get("crafts_html", "")}
      </section>
      <section class="panel">
        <h2 data-i18n="commands_h">Commands &amp; Settings</h2>
        <div class="cmd-list">{cmds_html}</div>
      </section>
    </div>

    <aside>
      <section class="panel">
        <h2 data-i18n="info_h">Package Info</h2>
        <div class="info-kv"><span class="info-k" data-i18n="platform_label">Format</span><span class="info-v">{fmt_label}</span></div>
        <div class="info-kv"><span class="info-k" data-i18n="compat_label">Compatibility</span><span class="info-v" data-i18n="{compat_key}">{ver_label}</span></div>
        <div class="info-kv"><span class="info-k" data-i18n="category_label">Category</span><span class="info-v">{item['cat'].capitalize()}</span></div>
      </section>
      <section class="panel">
        <h2 data-i18n="features_h">Highlights</h2>
        <ul id="detail-features" style="margin:0;padding-left:20px;line-height:1.8;">{feat_html}</ul>
      </section>
      <section class="panel">
        <h2 data-i18n="{install_h_key}">Installation</h2>
        <ol id="detail-install" style="margin:0;padding-left:20px;color:var(--muted);line-height:1.75;"></ol>
      </section>
    </aside>
  </main>
</div>
{render_footer()}
<script src="../data.js"></script>
<script src="../app.js"></script>
</body>
</html>"""


REDIRECT_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Redirecting to ExtraSurvival...</title>
  <meta http-equiv="refresh" content="0; url=/site/index.html">
  <script>
    (function() {
      var p = window.location.pathname || "/";
      if (window.location.protocol === "file:") {
        window.location.replace("./site/index.html");
      } else if (p.indexOf("/ExtraSurvival/") !== -1) {
        window.location.replace("/ExtraSurvival/site/index.html");
      } else {
        window.location.replace("/site/index.html");
      }
    })();
  </script>
</head>
<body style="background:#141517;color:#f0f2f5;font-family:sans-serif;padding:40px;text-align:center;">
  <p>Redirecting to <a href="./site/index.html" style="color:#52a535;">ExtraSurvival</a>...</p>
</body>
</html>"""


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / "packs").mkdir(parents=True, exist_ok=True)
    (ROOT / "textures").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets").mkdir(parents=True, exist_ok=True)

    hf_prev = WS_ROOT / "HyperFonts" / "preview.png"
    if hf_prev.exists():
        shutil.copy2(hf_prev, ROOT / "assets" / "hyperfonts_preview.png")

    (ROOT / "styles.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (ROOT / "data.js").write_text(build_data_js() + "\n", encoding="utf-8")
    (ROOT / "app.js").write_text(APP_JS.strip() + "\n", encoding="utf-8")
    (ROOT / "index.html").write_text(build_index_html(), encoding="utf-8")
    (ROOT / "search.html").write_text(build_search_html(), encoding="utf-8")

    for p in PACKS:
        (ROOT / "packs" / f"{p['id'].lower()}.html").write_text(_build_product_page(p, "datapack"), encoding="utf-8")
    for t in TEXTURES:
        (ROOT / "textures" / f"{t['slug']}.html").write_text(_build_product_page(t, "texture"), encoding="utf-8")

    (WS_ROOT / "index.html").write_text(REDIRECT_HTML + "\n", encoding="utf-8")
    (WS_ROOT / "404.html").write_text(REDIRECT_HTML + "\n", encoding="utf-8")

    print(f"Generated site/index.html, site/search.html, {len(PACKS)} pack pages, {len(TEXTURES)} texture pages + root redirectors!")


if __name__ == "__main__":
    main()
