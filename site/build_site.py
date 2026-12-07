import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WS_ROOT = ROOT.parent

# ============================================================================
# 1. MULTILINGUAL TRANSLATIONS (FR / EN / ES / DE)
# ============================================================================

UI_I18N = {
    "fr": {
        "nav_packs": "Datapacks",
        "nav_textures": "Packs de textures",
        "hero_title": "AMÉLIOREZ VOTRE SURVIE MINECRAFT",
        "hero_sub": "17 datapacks modulaires et 3 packs graphiques, légers et prêts pour le multijoueur.",
        "hero_cta": "Voir les Datapacks",
        "hero_textures": "Packs de textures",
        "search_placeholder": "Rechercher un pack, un bloc, une fonctionnalité...",
        "filter_all": "Tous",
        "filter_survival": "Survie",
        "filter_combat": "Combat",
        "filter_drops": "Drops & Loots",
        "filter_utility": "Utilitaire",
        "filter_world": "Monde & Crafts",
        "btn_card_download": "Télécharger",
        "btn_download_cf": "Télécharger sur CurseForge",
        "textures_title": "Packs de Textures Hyper",
        "textures_sub": "Packs graphiques haute visibilité pour Minecraft Java Edition.",
        "back_home": "← Retour au catalogue",
        "overview_h": "Description détaillée",
        "features_h": "Fonctionnalités principales",
        "commands_h": "Commandes & Paramètres",
        "info_h": "Informations",
        "compat_label": "Versions Java",
        "compat_text": "1.16 – 1.20.1 & 1.20.2 – 26.2+ (overlays inclus)",
        "compat_tex_text": "1.8 – 26.2+ (Vanilla, Sodium & OptiFine)",
        "category_label": "Catégorie",
        "platform_label": "Type",
        "install_h": "Installation (Datapack)",
        "install_steps": [
            "Cliquez sur « Télécharger sur CurseForge » et prenez l'archive de votre version.",
            "Ouvrez .minecraft/saves/VotreMonde/datapacks.",
            "Déposez le .zip dedans sans le décompresser.",
            "Lancez votre monde ou exécutez /reload en jeu."
        ],
        "tex_install_h": "Installation (Pack de textures)",
        "tex_install_steps": [
            "Cliquez sur « Télécharger sur CurseForge » pour récupérer le fichier .zip.",
            "Dans Minecraft : Options → Packs de ressources → Ouvrir le dossier.",
            "Déplacez le .zip dans le dossier resourcepacks.",
            "Activez le pack dans la colonne de droite puis cliquez sur Terminé."
        ],
        "footer_note": "ExtraSurvival • Conçu pour Minecraft Java Edition. Non affilié à Mojang ou Microsoft.",
        "lang_label": "Langue",
        "theme_light": "Clair",
        "theme_dark": "Sombre",
        "no_results": "Aucun pack ne correspond à votre recherche.",
        "bundle_cta": "Découvrir le pack complet ExtraHyperSurvival",
    },
    "en": {
        "nav_packs": "Datapacks",
        "nav_textures": "Texture Packs",
        "hero_title": "UPGRADE YOUR MINECRAFT SURVIVAL",
        "hero_sub": "17 modular datapacks and 3 visual packs, lightweight and server-ready.",
        "hero_cta": "Browse Datapacks",
        "hero_textures": "Texture Packs",
        "search_placeholder": "Search a pack, feature, or keyword...",
        "filter_all": "All",
        "filter_survival": "Survival",
        "filter_combat": "Combat",
        "filter_drops": "Drops & Loot",
        "filter_utility": "Utility",
        "filter_world": "World & Crafting",
        "btn_card_download": "Download",
        "btn_download_cf": "Download on CurseForge",
        "textures_title": "Hyper Texture Packs",
        "textures_sub": "Companion visual resource packs for Minecraft Java Edition.",
        "back_home": "← Back to catalog",
        "overview_h": "Detailed Overview",
        "features_h": "Key Features",
        "commands_h": "Commands & Settings",
        "info_h": "Package Info",
        "compat_label": "Java Versions",
        "compat_text": "1.16 – 1.20.1 & 1.20.2 – 26.2+ (automatic overlays)",
        "compat_tex_text": "1.8 – 26.2+ (Vanilla, Sodium & OptiFine)",
        "category_label": "Category",
        "platform_label": "Format",
        "install_h": "Quick Installation (Datapack)",
        "install_steps": [
            "Click 'Download on CurseForge' and pick the archive matching your MC version.",
            "Open .minecraft/saves/YourWorld/datapacks.",
            "Drop the .zip archive inside without extracting it.",
            "Load the world or run /reload in-game."
        ],
        "tex_install_h": "Quick Installation (Resource Pack)",
        "tex_install_steps": [
            "Click 'Download on CurseForge' to get the .zip archive.",
            "In Minecraft go to Options → Resource Packs → Open Pack Folder.",
            "Place the .zip file directly inside resourcepacks.",
            "Enable the pack in Selected and click Done."
        ],
        "footer_note": "ExtraSurvival • Built for Minecraft Java Edition. Not affiliated with Mojang or Microsoft.",
        "lang_label": "Language",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "no_results": "No packs match your search.",
        "bundle_cta": "Explore the all-in-one ExtraHyperSurvival bundle",
    },
    "es": {
        "nav_packs": "Datapacks",
        "nav_textures": "Packs de Texturas",
        "hero_title": "MEJORA TU SUPERVIVENCIA MINECRAFT",
        "hero_sub": "17 datapacks modulares y 3 packs gráficos, ligeros y listos para servidores.",
        "hero_cta": "Ver Datapacks",
        "hero_textures": "Packs de Texturas",
        "search_placeholder": "Buscar un pack, bloque o función...",
        "filter_all": "Todos",
        "filter_survival": "Supervivencia",
        "filter_combat": "Combate",
        "filter_drops": "Drops y Botín",
        "filter_utility": "Utilidad",
        "filter_world": "Mundo y Crafteos",
        "btn_card_download": "Descargar",
        "btn_download_cf": "Descargar en CurseForge",
        "textures_title": "Packs de Texturas Hyper",
        "textures_sub": "Packs visuales complementarios para Minecraft Java Edition.",
        "back_home": "← Volver al catálogo",
        "overview_h": "Descripción detallada",
        "features_h": "Características principales",
        "commands_h": "Comandos y Ajustes",
        "info_h": "Información",
        "compat_label": "Versiones Java",
        "compat_text": "1.16 – 1.20.1 & 1.20.2 – 26.2+ (overlays automáticos)",
        "compat_tex_text": "1.8 – 26.2+ (Vanilla, Sodium y OptiFine)",
        "category_label": "Categoría",
        "platform_label": "Formato",
        "install_h": "Instalación rápida (Datapack)",
        "install_steps": [
            "Pulsa «Descargar en CurseForge» y baja tu versión.",
            "Abre .minecraft/saves/TuMundo/datapacks.",
            "Coloca el archivo .zip sin descomprimir.",
            "Carga el mundo o ejecuta /reload."
        ],
        "tex_install_h": "Instalación rápida (Texturas)",
        "tex_install_steps": [
            "Pulsa «Descargar en CurseForge» para bajar el .zip.",
            "En Minecraft: Opciones → Paquetes de recursos → Abrir carpeta.",
            "Mueve el .zip a la carpeta resourcepacks.",
            "Activa el pack y pulsa Aceptar."
        ],
        "footer_note": "ExtraSurvival • Creado para Minecraft Java Edition. No afiliado a Mojang ni Microsoft.",
        "lang_label": "Idioma",
        "theme_light": "Claro",
        "theme_dark": "Oscuro",
        "no_results": "Ningún pack coincide con tu búsqueda.",
        "bundle_cta": "Ver el paquete completo ExtraHyperSurvival",
    },
    "de": {
        "nav_packs": "Datapacks",
        "nav_textures": "Texturpakete",
        "hero_title": "VERBESSERE DEIN MINECRAFT SURVIVAL",
        "hero_sub": "17 modulare Datapacks und 3 Grafikpakete — schlank und bereit für Multiplayer.",
        "hero_cta": "Datapacks ansehen",
        "hero_textures": "Texturpakete",
        "search_placeholder": "Pack, Funktion oder Stichwort suchen...",
        "filter_all": "Alle",
        "filter_survival": "Survival",
        "filter_combat": "Kampf",
        "filter_drops": "Drops & Beute",
        "filter_utility": "Werkzeuge",
        "filter_world": "Welt & Rezepte",
        "btn_card_download": "Herunterladen",
        "btn_download_cf": "Auf CurseForge laden",
        "textures_title": "Hyper Texturpakete",
        "textures_sub": "Passende Ressourcenpakete für Minecraft Java Edition.",
        "back_home": "← Zurück zur Übersicht",
        "overview_h": "Ausführliche Beschreibung",
        "features_h": "Hauptfunktionen",
        "commands_h": "Befehle & Einstellungen",
        "info_h": "Paket-Info",
        "compat_label": "Java-Versionen",
        "compat_text": "1.16 – 1.20.1 & 1.20.2 – 26.2+ (automatische Overlays)",
        "compat_tex_text": "1.8 – 26.2+ (Vanilla, Sodium & OptiFine)",
        "category_label": "Kategorie",
        "platform_label": "Format",
        "install_h": "Schnelle Installation (Datapack)",
        "install_steps": [
            "Klicke auf „Auf CurseForge laden“ und wähle deine Version.",
            "Öffne .minecraft/saves/DeineWelt/datapacks.",
            "Lege die .zip-Datei unentpackt hinein.",
            "Lade die Welt oder führe /reload aus."
        ],
        "tex_install_h": "Schnelle Installation (Texturpaket)",
        "tex_install_steps": [
            "Klicke auf „Auf CurseForge laden“, um die .zip-Datei zu erhalten.",
            "In Minecraft: Optionen → Ressourcenpakete → Ordner öffnen.",
            "Lege die .zip-Datei in den Ordner resourcepacks.",
            "Aktiviere das Paket und klicke auf Fertig."
        ],
        "footer_note": "ExtraSurvival • Für Minecraft Java Edition. Nicht mit Mojang oder Microsoft verbunden.",
        "lang_label": "Sprache",
        "theme_light": "Hell",
        "theme_dark": "Dunkel",
        "no_results": "Keine Pakete gefunden.",
        "bundle_cta": "Komplettpaket ExtraHyperSurvival ansehen",
    },
}

# Category SVG pictograms (Modrinth-style crisp 16x16 monochrome SVGs)
CAT_SVGS = {
    "all": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><rect x="1.5" y="1.5" width="5.5" height="5.5" rx="1"/><rect x="9" y="1.5" width="5.5" height="5.5" rx="1"/><rect x="1.5" y="9" width="5.5" height="5.5" rx="1"/><rect x="9" y="9" width="5.5" height="5.5" rx="1"/></svg>',
    "survival": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 1.5L2.5 3.8v4.1c0 3.3 2.3 5.9 5.5 6.6 3.2-.7 5.5-3.3 5.5-6.6V3.8L8 1.5z"/></svg>',
    "combat": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 13L13 3M13 13L3 3M4 10l2 2M12 10l-2 2"/></svg>',
    "drops": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="4" width="12" height="9.5" rx="1.2"/><path d="M2 8h12M6.8 7v2.5h2.4V7"/></svg>',
    "utility": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M3 13l7-7M8.5 3.5c2 0 4 1.5 4.5 4M6 4l4 4"/></svg>',
    "world": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><polygon points="8,1.5 14,4.8 14,11.2 8,14.5 2,11.2 2,4.8"/><path d="M8 8v6.5M8 8l6-3.2M8 8L2 4.8"/></svg>',
}

PACKS = [
    {
        "id": "ExtraHyperSurvival",
        "cat": "survival",
        "ns": "extrahypersurvival",
        "desc": {
            "fr": "Le pack tout-en-un combinant les 16 datapacks ExtraSurvival sans aucun conflit de loot tables.",
            "en": "The all-in-one bundle combining all 16 ExtraSurvival datapacks with zero loot table conflicts.",
            "es": "El paquete todo-en-uno que combina los 16 datapacks sin conflictos de tablas de botín.",
            "de": "Das Komplettpaket mit allen 16 Datapacks ohne Loot-Table-Konflikte.",
        },
        "long_desc": {
            "fr": "ExtraHyperSurvival rassemble l'intégralité des 16 datapacks ExtraSurvival en une seule archive prête pour les serveurs survie, SMP entre amis ou parties solo. Toutes les tables de butin (ExtraMobHeads et ExtraMobEggDrops) ont été fusionnées proprement dans un système unifié afin que les drops de têtes et d'œufs fonctionnent ensemble sans jamais s'écraser.\n\nChaque module conserve son propre espace de noms (/function extranophantoms:..., /function extraantimobgrief:..., /function extradeathban:...) ce qui vous permet d'activer, configurer ou désactiver n'importe quelle fonctionnalité à chaud pendant la partie.",
            "en": "ExtraHyperSurvival unifies all 16 ExtraSurvival datapacks into one clean archive ready for SMP servers and singleplayer worlds. Loot tables for both ExtraMobHeads and ExtraMobEggDrops are properly merged so head drops and spawn egg drops roll cleanly together without overwriting vanilla drops or each other.\n\nEvery included system retains its own namespace commands, allowing server admins to configure DeathBan timers, Phantom protection, Stack Unlocker caps, and craft recipes independently.",
            "es": "ExtraHyperSurvival combina los 16 datapacks ExtraSurvival en un único archivo sin conflictos de tablas de botín. ExtraMobHeads y ExtraMobEggDrops se ejecutan en paralelo conservando los drops vanilla y permitiendo configurar cada módulo de forma individual.",
            "de": "ExtraHyperSurvival vereint alle 16 ExtraSurvival-Datapacks in einem einzigen Archiv ohne Loot-Table-Konflikte. Kopf- und Spawn-Ei-Drops laufen parallel zu Vanilla-Drops und jedes Modul bleibt separat per Funktion steuerbar.",
        },
        "features": {
            "fr": ["Inclut les 16 modules Extra* en un seul zip", "Aucune collision entre MobHeads et MobEggDrops", "Chaque module activable/désactivable indépendamment", "Overlays automatiques pour Minecraft 1.16 jusqu'à 26.2+"],
            "en": ["Includes all 16 Extra* modules in one archive", "Zero conflict between MobHeads and MobEggDrops", "Each module can be toggled independently", "Automatic overlays for Minecraft 1.16 through 26.2+"],
            "es": ["Incluye los 16 módulos Extra* en un archivo", "Sin conflictos entre MobHeads y MobEggDrops", "Cada módulo se puede activar o desactivar por separado", "Compatible desde Minecraft 1.16 hasta 26.2+"],
            "de": ["Enthält alle 16 Extra*-Module in einer Datei", "Kein Konflikt zwischen MobHeads und MobEggDrops", "Jedes Modul einzeln umschaltbar", "Automatische Overlays für Minecraft 1.16 bis 26.2+"],
        },
        "cmds": ["/function extranophantoms:enable", "/function extraantimobgrief:settings", "/function extracraftrecipes:list", "/function extramultitool:give_diamond"],
    },
    {
        "id": "ExtraNoPhantoms",
        "cat": "survival",
        "ns": "extranophantoms",
        "desc": {
            "fr": "Désactive le spawn naturel et manuel des fantômes avec avertissement dans le chat.",
            "en": "Disables natural and manual phantom spawning with a clear chat warning on spawn egg use.",
            "es": "Desactiva la aparición natural y manual de fantasmas con aviso en el chat.",
            "de": "Deaktiviert natürliches und manuelles Spawnen von Phantomen mit Chat-Hinweis.",
        },
        "long_desc": {
            "fr": "Marre de vous faire harceler par les fantômes dès que vous minez ou construisez plusieurs nuits sans dormir ? ExtraNoPhantoms règle automatiquement la gamerule doInsomnia à false dès le chargement du monde et intercepte également toute apparition manuelle.\n\nSi un joueur clique sur un bloc avec un œuf de Phantom (ou tente d'en faire apparaître un), le mob est bloqué et un message clair est affiché dans le chat. La membrane de Phantom reste accessible autrement (par exemple via les chats ou ExtraCraftRecipes) et vous pouvez réactiver les fantômes en une commande.",
            "en": "ExtraNoPhantoms eliminates Phantom annoyance cleanly on servers and solo worlds. Upon loading, it disables phantom insomnia spawning and monitors manual spawn attempts via spawn eggs or commands.\n\nWhen a player tries to spawn a Phantom manually with a spawn egg, the spawn is cancelled and an informative English chat message notifies the player that Phantoms are disabled. Admins can toggle them back on anytime with one command.",
            "es": "ExtraNoPhantoms elimina la aparición natural de fantasmas y bloquea los intentos manuales con huevos generadores enviando un aviso claro en el chat.",
            "de": "ExtraNoPhantoms deaktiviert sowohl natürliches Spawnen durch Schlaflosigkeit als auch manuelles Beschwören über Spawn-Eier inklusive klarem Chat-Hinweis.",
        },
        "features": {
            "fr": ["Désactive doInsomnia / spawn_phantoms", "Bloque les œufs de spawn et /summon", "Message d'alerte lors d'un clic avec un œuf de fantôme", "Réactivation immédiate par commande"],
            "en": ["Disables doInsomnia / spawn_phantoms", "Blocks spawn eggs and /summon", "Chat warning when clicking a Phantom Spawn Egg", "Instant toggle via function commands"],
            "es": ["Desactiva doInsomnia / spawn_phantoms", "Bloquea huevos generadores y /summon", "Aviso en el chat al usar un huevo de fantasma", "Reactivable con un comando"],
            "de": ["Deaktiviert doInsomnia / spawn_phantoms", "Blockiert Spawn-Eier und /summon", "Chat-Warnung bei Klick mit Phantom-Spawn-Ei", "Jederzeit per Befehl umschaltbar"],
        },
        "cmds": ["/function extranophantoms:disable", "/function extranophantoms:enable", "/function extranophantoms:status"],
    },
    {
        "id": "ExtraAntiMobGrief",
        "cat": "survival",
        "ns": "extraantimobgrief",
        "desc": {
            "fr": "Empêche tous les mobs (Creepers, Endermen, Ghasts, Withers...) de casser vos blocs, avec option fantômes intégrée.",
            "en": "Prevents all mobs from griefing blocks, plus an optional Phantom toggle (OFF by default) in settings.",
            "es": "Evita que todos los mobs destruyan bloques, con opción de fantasmas en ajustes.",
            "de": "Verhindert Block-Griefing durch alle Mobs, inkl. optionaler Phantom-Einstellung.",
        },
        "long_desc": {
            "fr": "Protégez vos constructions sans supprimer les fermes à villageois grâce à ExtraAntiMobGrief. Le pack empêche les Creepers d'exploser le décor, les Endermen de voler des blocs, et neutralise les dégâts de terrain des Ghasts, Withers et Zombies sur les portes.\n\nUn menu interactif directement accessible en jeu (/function extraantimobgrief:settings) vous permet aussi d'activer ou désactiver le blocage des fantômes intégré (désactivé par défaut).",
            "en": "Protect builds and redstone contraptions without disabling standard gameplay. ExtraAntiMobGrief stops Creepers, Endermen, Ghasts, Withers, and door-breaking Zombies from destroying blocks across every dimension.\n\nRunning /function extraantimobgrief:settings opens a clickable chat settings panel including an optional Phantom spawn toggle (disabled by default).",
            "es": "Protege tus construcciones frente a Creepers, Endermen, Ghasts y Withers. Incluye un menú interactivo en el chat (/function extraantimobgrief:settings) con control opcional de fantasmas.",
            "de": "Schützt Gebäude vor Creeper-Explosionen, Enderman-Blöcken, Ghasts und Withers. Enthält ein klickbares Einstellungsmenü (/function extraantimobgrief:settings) mit optionalem Phantom-Schalter.",
        },
        "features": {
            "fr": ["Bloque Endermen, Creepers, Ghasts, Withers et Zombies", "Menu interactif cliquable dans le chat", "Option fantômes intégrée (désactivée de base)", "Aucun lag côté serveur"],
            "en": ["Blocks Endermen, Creepers, Ghasts, Withers, and Zombies", "Interactive clickable settings menu in chat", "Built-in optional Phantom toggle (disabled by default)", "Zero server lag"],
            "es": ["Bloquea Endermen, Creepers, Ghasts, Withers y Zombies", "Menú interactivo /function extraantimobgrief:settings", "Bloqueo opcional de fantasmas (desactivado por defecto)", "Sin impacto en el rendimiento"],
            "de": ["Blockiert Endermen, Creeper, Ghasts, Wither und Zombies", "Interaktives Menü via /function extraantimobgrief:settings", "Optionaler Phantom-Schutz (standardmäßig aus)", "Keine Server-Verzögerung"],
        },
        "cmds": ["/function extraantimobgrief:settings", "/function extraantimobgrief:phantoms_on", "/function extraantimobgrief:phantoms_off", "/function extraantimobgrief:disable", "/function extraantimobgrief:enable"],
    },
    {
        "id": "ExtraMobHeads",
        "cat": "drops",
        "ns": "extramobheads",
        "desc": {
            "fr": "Ajoute une chance équilibrée de drop de tête sur les mobs tués, augmentée par Butin (Looting).",
            "en": "Adds balanced mob head drops on player kills, boosted by Looting while preserving all vanilla drops.",
            "es": "Añade probabilidad de obtener cabezas de mobs al matarlos, mejorada con Botín.",
            "de": "Fügt ausgewogene Mob-Kopf-Drops bei Spielerkills hinzu, erhöht durch Plünderung.",
        },
        "long_desc": {
            "fr": "Collectionnez les trophées de chaque créature du jeu ! ExtraMobHeads injecte un jet de probabilité secondaire dans les tables de butin vanilla lorsqu'un mob est tué par un joueur : vous conservez toujours 100 % du loot normal (viande, os, perles...) tout en ayant entre 10 % et 35 % de chance d'obtenir la tête correspondante selon la rareté et l'enchantement Butin.\n\nLes boss majeurs (Ender Dragon, Wither) garantissent un drop de 100 % sur leur tête.",
            "en": "Collect trophies from every mob across the Overworld, Nether, and End. ExtraMobHeads adds a clean bonus loot pool onto vanilla mob loot tables triggered only by player kills, meaning normal drops stay 100% intact.\n\nDrop rates scale cleanly from 10% for common mobs up to 35% with Looting III on tough mobs, and 100% on Bosses.",
            "es": "Colecciona cabezas de todos los mobs conservando el 100 % de sus drops vanilla. Probabilidades equilibradas desde 10 % hasta 35 % con Botín III, y 100 % en jefes.",
            "de": "Sammle Trophäenköpfe aller Mobs bei vollem Erhalt aller Vanilla-Drops. Drop-Chancen skalieren sauber mit Plünderung bis 35 % (Bosse 100 %).",
        },
        "features": {
            "fr": ["10 % à 20 % de base selon la rareté (100 % Bosses)", "Bonus Butin (Looting I–III) jusqu'à 35 %", "100 % des loots vanilla conservés", "Compatible 1.16 – 26.2+"],
            "en": ["10% to 20% base chance by rarity (100% Bosses)", "Looting I–III bonus up to 35%", "Preserves 100% of vanilla drops", "Works across 1.16 – 26.2+"],
            "es": ["10 % a 20 % base según rareza (100 % Jefes)", "Bonus de Botín hasta 35 %", "Conserva el 100 % del botín vanilla", "Compatible 1.16 – 26.2+"],
            "de": ["10 % bis 20 % Basischance (100 % Bosse)", "Plünderung-Bonus bis 35 %", "Alle Vanilla-Drops bleiben erhalten", "Kompatibel 1.16 – 26.2+"],
        },
        "cmds": ["Automatic on player kill — no setup required (see probability table below)"],
        "table_html": """
        <table class="mc-table">
          <thead><tr><th>Category</th><th>Base</th><th>Looting I</th><th>Looting II</th><th>Looting III</th></tr></thead>
          <tbody>
            <tr><td>Common Mobs (Zombie, Skeleton, Creeper, Cow, Pig, Sheep, Chicken, Spider...)</td><td>10%</td><td>13%</td><td>16%</td><td>19%</td></tr>
            <tr><td>Medium Mobs (Blaze, Enderman, Cave Spider, Magma Cube, Wither Skeleton, Piglin)</td><td>12%</td><td>15%</td><td>18%</td><td>21%</td></tr>
            <tr><td>Rare Passive / Neutral (Mooshroom, Ocelot, Villager, Witch)</td><td>15%</td><td>19%</td><td>23%</td><td>27%</td></tr>
            <tr><td>Tough Mobs (Ghast, Iron Golem, Guardian)</td><td>20%</td><td>25%</td><td>30%</td><td>35%</td></tr>
            <tr><td>Bosses (Ender Dragon, Wither)</td><td>100%</td><td>100%</td><td>100%</td><td>100%</td></tr>
          </tbody>
        </table>""",
    },
    {
        "id": "ExtraMobEggDrops",
        "cat": "drops",
        "ns": "extramobeggdrops",
        "desc": {
            "fr": "Permet d'obtenir le véritable œuf de spawn officiel de n'importe quel mob du jeu avec un taux rare.",
            "en": "Grants a rare chance to drop the official spawn egg for every mob in Minecraft when killed by a player.",
            "es": "Añade una probabilidad rara de soltar el huevo generador oficial de cualquier mob.",
            "de": "Gibt eine seltene Chance auf das offizielle Spawn-Ei jedes Mobs bei Spielerkills.",
        },
        "long_desc": {
            "fr": "Transportez facilement des villageois, créez des spawners personnalisés ou peuplez vos bases ! ExtraMobEggDrops couvre l'ensemble des 88 créatures disposant d'un œuf de spawn officiel dans Minecraft.\n\nLes animaux classiques de ferme (vache, poule, cochon, mouton...) offrent 12 % de chance de base (jusqu'à 21 % avec Butin III), tandis que les créatures hostiles et élites proposent des taux plus rares afin de préserver la difficulté survie.",
            "en": "Move villagers, stock custom spawners, or build survival zoos without tedious boat transport. ExtraMobEggDrops assigns the official Minecraft Spawn Egg drop to every supported mob entity killed by a player.\n\nClassic passive farm mobs drop eggs at 12% base chance (scaling to 21% with Looting III), while hostile and elite mobs keep rarer, balanced survival rates.",
            "es": "Obtén el huevo generador oficial de los 88 mobs disponibles en el juego al derrotarlos. Tasa base de 12 % en animales de granja y 6 % / 3 % en hostiles y élites.",
            "de": "Erhalte offizielle Spawn-Eier aller 88 unterstützen Mobs bei Spielerkills — ideal für Farmen und Spawner.",
        },
        "features": {
            "fr": ["Couvre les 88 mobs ayant un œuf officiel", "12 % sur les animaux classiques (vache, poule, cochon, mouton)", "Boosté par l'enchantement Butin (Looting I–III)", "Tableaux de probabilités clairs et équilibrés"],
            "en": ["Covers all 88 mobs with official spawn eggs", "12% base chance on classic farm mobs (cow, chicken, pig, sheep)", "Boosted by Looting I–III enchantment", "Balanced survival drop probabilities"],
            "es": ["Cubre los 88 mobs con huevo oficial", "12 % base en animales clásicos (vaca, pollo, cerdo, oveja)", "Aumenta con el encantamiento Botín", "Probabilidades equilibradas para supervivencia"],
            "de": ["Deckt alle 88 Mobs mit offiziellem Spawn-Ei ab", "12 % Basis bei Nutztieren (Kuh, Huhn, Schwein, Schaf)", "Erhöht durch Plünderung", "Ausgewogene Survival-Raten"],
        },
        "cmds": ["Automatic on player kill (see probability table below)"],
        "table_html": """
        <table class="mc-table">
          <thead><tr><th>Mob Tier</th><th>Base</th><th>Looting I</th><th>Looting II</th><th>Looting III</th></tr></thead>
          <tbody>
            <tr><td>Classic Passive & Farm Mobs (Cow, Chicken, Pig, Sheep, Rabbit, Horse, Wolf, Fox, Bee, Villager...)</td><td>12%</td><td>15%</td><td>18%</td><td>21%</td></tr>
            <tr><td>Standard Hostile Mobs (Creeper, Zombie, Skeleton, Spider, Blaze, Enderman, Phantom...)</td><td>6%</td><td>8%</td><td>10%</td><td>12%</td></tr>
            <tr><td>Rare & Elite Mobs (Warden, Elder Guardian, Evoker, Ravager, Wither Skeleton...)</td><td>3%</td><td>4%</td><td>5%</td><td>6%</td></tr>
          </tbody>
        </table>""",
    },
    {
        "id": "ExtraPlayerHeadDrop",
        "cat": "drops",
        "ns": "extraplayerheaddrop",
        "desc": {
            "fr": "Fait tomber la tête du joueur vaincu avec son skin exact lors d'un combat PvP.",
            "en": "Drops the defeated player's head with their exact skin during PvP combat.",
            "es": "Suelta la cabeza del jugador derrotado con su skin en combate PvP.",
            "de": "Lässt den Kopf des besiegten Spielers mit seinem Skin im PvP fallen.",
        },
        "long_desc": {
            "fr": "Récompensez chaque duel PvP sur votre serveur SMP ou faction : lorsqu'un joueur en élimine un autre, la victime laisse tomber sa propre tête portant automatiquement son skin à jour via la fonction native minecraft:fill_player_head.\n\nParfait pour décorer des salles des trophées sans installer de plugin externe.",
            "en": "Reward PvP victories cleanly in vanilla datapack form. Whenever one player defeats another, the victim drops a player head populated natively with their live Minecraft skin using minecraft:fill_player_head.\n\nAdmins can turn head drops on or off at any time.",
            "es": "Cuando un jugador derrota a otro en PvP, deja caer su propia cabeza con su skin exacto usando funciones nativas vanilla.",
            "de": "Bei jedem PvP-Kill droppt der besiegte Spieler seinen eigenen Spielerkopf mit aktuellem Skin über natives minecraft:fill_player_head.",
        },
        "features": {
            "fr": ["Utilise minecraft:fill_player_head natif", "Déclenché uniquement sur kill par joueur", "Activable/désactivable à chaud"],
            "en": ["Uses native minecraft:fill_player_head", "Triggers only on player kills", "Toggleable anytime"],
            "es": ["Usa minecraft:fill_player_head nativo", "Solo al matar un jugador", "Activable/desactivable en cualquier momento"],
            "de": ["Nutzt natives minecraft:fill_player_head", "Nur bei Spielerkills", "Jederzeit umschaltbar"],
        },
        "cmds": ["/function extraplayerheaddrop:disable", "/function extraplayerheaddrop:enable", "/function extraplayerheaddrop:status"],
    },
    {
        "id": "ExtraOldPvP",
        "cat": "combat",
        "ns": "extraoldpvp",
        "desc": {
            "fr": "Restaure le PvP spam-click façon Minecraft 1.8 en supprimant le cooldown d'attaque.",
            "en": "Restores 1.8-style spam-click PvP by removing the attack cooldown.",
            "es": "Restaura el PvP estilo 1.8 sin enfriamiento de ataque.",
            "de": "Stellt das 1.8-Spam-Click-PvP ohne Angriffs-Cooldown wieder her.",
        },
        "long_desc": {
            "fr": "Retrouvez la réactivité nerveuse du combat Minecraft 1.8 jusque sur les toutes dernières versions modernes (1.21+ et 26.2+). ExtraOldPvP règle l'attribut d'attack_speed de chaque joueur à 1024 afin de supprimer totalement l'attente entre deux coups.\n\nLorsque vous désactivez le module avec /function extraoldpvp:disable, la vitesse d'attaque vanilla (4.0) est restaurée immédiatement et proprement pour tous les joueurs.",
            "en": "Bring back classic 1.8 spam-click combat on modern Minecraft versions without losing modern blocks or items. ExtraOldPvP removes weapon swing delay by raising players' attack speed attribute cleanly.\n\nDisabling the pack immediately restores standard vanilla 4.0 attack speed.",
            "es": "Recupera la fluidez del combate PvP 1.8 en versiones modernas eliminando el cooldown del arma. Restaura 4.0 al instante si lo desactivas.",
            "de": "Bringt schnelles 1.8-PvP ohne Angriffspause in moderne Versionen zurück und stellt beim Deaktivieren sauber 4.0 wieder her.",
        },
        "features": {
            "fr": ["Vitesse d'attaque réglée à 1024", "Restaure 4.0 automatiquement à la désactivation", "Compatible 1.16 à 26.2+"],
            "en": ["Sets attack speed to 1024", "Cleanly restores 4.0 when disabled", "Compatible with 1.16 to 26.2+"],
            "es": ["Velocidad de ataque a 1024", "Restaura 4.0 al desactivar", "Compatible 1.16 a 26.2+"],
            "de": ["Angriffsgeschwindigkeit auf 1024", "Setzt beim Deaktivieren auf 4.0 zurück", "Kompatibel mit 1.16 bis 26.2+"],
        },
        "cmds": ["/function extraoldpvp:disable", "/function extraoldpvp:enable", "/function extraoldpvp:status"],
    },
    {
        "id": "ExtraMobHealthBar",
        "cat": "combat",
        "ns": "extramobhealthbar",
        "desc": {
            "fr": "Affiche des cœurs ❤ au-dessus des mobs frappés puis restaure leur nom normal après 5 secondes.",
            "en": "Displays heart emojis ❤ above damaged mobs and restores normal nametags after 5 seconds.",
            "es": "Muestra corazones ❤ sobre los mobs golpeados y desaparece tras 5 segundos.",
            "de": "Zeigt Herz-Emojis ❤ über getroffenen Mobs und blendet sie nach 5 Sekunden wieder aus.",
        },
        "long_desc": {
            "fr": "Visualisez exactement la vie restante des créatures pendant le combat ! Dès qu'un joueur frappe un mob, une barre dynamique de cœurs ❤ colorés apparaît au-dessus de sa tête.\n\nAu bout de 5 secondes hors combat, l'étiquette disparaît proprement — et vos animaux ou villageois renommés avec une étiquette ne sont jamais modifiés.",
            "en": "Track enemy HP effortlessly during combat without HUD clutter. Whenever a mob takes damage, ExtraMobHealthBar renders colorful heart symbols ❤ directly above it.\n\nAfter 5 seconds without taking hits, the nametag disappears automatically. Player-named pets and mobs with custom tags are never overwritten.",
            "es": "Visualiza corazones ❤ sobre los enemigos al golpearlos; se ocultan tras 5 segundos sin combate y respetan mascotas con nombre.",
            "de": "Zeigt farbige Herz-Symbole ❤ über getroffenen Gegnern und blendet sich nach 5 Sekunden automatisch wieder aus. Benannte Haustiere bleiben unberührt.",
        },
        "features": {
            "fr": ["Affichage en cœurs ❤ selon la vie restante", "Ne modifie pas les animaux déjà renommés", "Disparition automatique après 5 secondes"],
            "en": ["Heart emojis ❤ matching remaining HP", "Never overwrites player-named pets", "Auto-hides after 5 seconds out of combat"],
            "es": ["Corazones ❤ según la vida restante", "Respeta mascotas con etiqueta", "Se oculta tras 5 segundos"],
            "de": ["Herz-Emojis ❤ passend zu den verbleibenden LP", "Überschreibt keine benannten Haustiere", "Verschwindet nach 5 Sekunden automatisch"],
        },
        "cmds": ["/function extramobhealthbar:disable", "/function extramobhealthbar:enable", "/function extramobhealthbar:status"],
    },
    {
        "id": "ExtraDeathBan",
        "cat": "combat",
        "ns": "extradeathban",
        "desc": {
            "fr": "Verrouille les joueurs morts pendant 30 min (configurable) en Spectateur sur leur bloc de mort avec Title.",
            "en": "Locks dead players in Spectator on their death block for 30 min (configurable) with a live countdown title.",
            "es": "Bloquea a los jugadores muertos en Espectador en su bloque de muerte con cuenta regresiva.",
            "de": "Sperrt gestorbene Spieler im Zuschauermodus am Todesblock mit Countdown-Title.",
        },
        "long_desc": {
            "fr": "Ajoutez un véritable enjeu hardcore temporaire sans déconnecter vos joueurs du serveur ! Lorsqu'un joueur meurt, ExtraDeathBan enregistre son bloc exact de mort, le passe en mode Spectateur et l'immobilise sur place avec un grand Title propre indiquant les minutes et secondes restantes.\n\nPar défaut réglé à 30 minutes, le temps peut être ajusté à 10 ou 5 minutes et un administrateur peut libérer tout le monde à tout moment via /function extradeathban:unban_all.",
            "en": "Raise the survival stakes without kicking friends off the server. On death, ExtraDeathBan locks the player in Spectator mode right at their death block and displays a crisp countdown title (MM:SS).\n\nDefault lockout is 30 minutes, with quick presets for 10m and 5m plus an instant admin unban command.",
            "es": "Añade tensión survival sin expulsar del servidor: al morir quedas en Espectador bloqueado en el punto exacto con contador en pantalla.",
            "de": "Temporärer Hardcore-Modus ohne Server-Kick: Tote Spieler werden im Zuschauermodus am Todesblock mit MM:SS-Countdown fixiert.",
        },
        "features": {
            "fr": ["Title propre avec minutes et secondes restantes", "Position verrouillée sur le bloc exact de la mort", "Durée configurable (5m, 10m, 30m) et déban rapide"],
            "en": ["Clean title showing remaining MM:SS", "Locked in Spectator on exact death block", "Configurable duration (5m, 10m, 30m) & instant unban"],
            "es": ["Título limpio con tiempo restante", "Bloqueado en Espectador en el punto de muerte", "Duración configurable (5m, 10m, 30m)"],
            "de": ["Sauberer Title mit Restzeit MM:SS", "Im Zuschauermodus am Todesblock fixiert", "Konfigurierbare Dauer (5m, 10m, 30m)"],
        },
        "cmds": ["/function extradeathban:set_30m", "/function extradeathban:set_10m", "/function extradeathban:set_5m", "/function extradeathban:unban_all"],
    },
    {
        "id": "ExtraMultitool",
        "cat": "utility",
        "ns": "extramultitool",
        "desc": {
            "fr": "OmniTool coloré (Pierre à Netherite) qui s'adapte en Pioche, Hache, Pelle, Houe ou Épée avec enchants conservés.",
            "en": "Colored OmniTool (Stone to Netherite) that auto-switches to Pickaxe, Axe, Shovel, Hoe, or Sword keeping enchants.",
            "es": "OmniTool que cambia automáticamente entre Pico, Hacha, Pala, Azada y Espada conservando encantamientos.",
            "de": "OmniTool, das automatisch zwischen Spitzhacke, Axt, Schaufel, Hacke und Schwert wechselt.",
        },
        "long_desc": {
            "fr": "Libérez votre barre d'inventaire avec un véritable outil tout-en-un intelligent ! Disponible en Pierre, Fer, Diamant et Netherite avec un nom dégradé et un lore détaillé, l'ExtraMultitool analyse ce que vous visez : dès que vous attaquez du bois il devient Hache, de la terre/sable il devient Pelle, des feuilles/cultures il devient Houe, un mob il devient Épée, et sur la pierre ou tout bloc inconnu il reste Pioche.\n\nChaque transformation conserve intégralement la durabilité actuelle et tous vos enchantements appliqués (Efficacité, Fortune, Toucher de Soie, Solidité, Raccommodage...).",
            "en": "Replace five hotbar slots with one smart adaptive tool. Available in Stone, Iron, Diamond, and Netherite tiers, the ExtraMultitool inspects your target block or mob and transforms seamlessly into an Axe, Shovel, Hoe, Sword, or defaults back to Pickaxe.\n\nEvery morph preserves 100% of remaining durability and all applied enchantments.",
            "es": "Una sola herramienta inteligente en Piedra, Hierro, Diamante o Netherita que se adapta a cualquier bloque o enemigo manteniendo encantamientos y durabilidad.",
            "de": "Ein intelligentes Werkzeug in Stein, Eisen, Diamant oder Netherit, das sich automatisch an Block oder Gegner anpasst und Haltbarkeit sowie Verzauberungen behält.",
        },
        "features": {
            "fr": ["Passe en Hache sur bois, Pelle sur terre, Épée sur mobs", "Fallback automatique sur Pioche pour tous les autres blocs", "Conserve 100 % de la durabilité et des enchantements", "4 tiers : Pierre, Fer, Diamant, Netherite"],
            "en": ["Switches to Axe on wood, Shovel on dirt, Sword on mobs", "Pickaxe fallback on other blocks", "Preserves 100% durability and enchantments", "4 tiers: Stone, Iron, Diamond, Netherite"],
            "es": ["Cambia a Hacha en madera, Pala en tierra y Espada en mobs", "Vuelve a Pico en bloques desconocidos", "Conserva durabilidad y encantamientos", "4 niveles disponibles"],
            "de": ["Wechselt zu Axt, Schaufel, Hacke oder Schwert", "Spitzhacken-Fallback bei anderen Blöcken", "Behält Haltbarkeit und Verzauberungen", "4 Stufen: Stein bis Netherit"],
        },
        "cmds": ["/function extramultitool:give_stone", "/function extramultitool:give_iron", "/function extramultitool:give_diamond", "/function extramultitool:give_netherite"],
    },
    {
        "id": "ExtraEnderPocket",
        "cat": "utility",
        "ns": "extraenderpocket",
        "desc": {
            "fr": "Objet Ender Pocket non-posable pour ouvrir un stockage portable partout, y compris dans le Nether et l'End.",
            "en": "Non-placeable Ender Pocket item to access portable storage anywhere, including the Nether and End.",
            "es": "Objeto Ender Pocket no colocable para abrir almacenamiento portátil en cualquier dimensión.",
            "de": "Nicht platzierbares Ender-Pocket-Item für mobilen Zugriff in Overworld, Nether und End.",
        },
        "long_desc": {
            "fr": "Accédez à votre stockage portable sans jamais poser un bloc par accident ! Contrairement aux anciens datapacks qui posaient un vrai Ender Chest contre un mur (et pouvaient le dupliquer ou bloquer le joueur), ExtraEnderPocket utilise un objet non-posable dédié avec l'apparence d'un Ender Chest.\n\nUn clic droit dans l'Overworld, le Nether ou l'End ouvre instantanément l'interface portable sans placer aucun bloc dans le monde.",
            "en": "Access your portable storage anywhere with zero accidental block placement. Unlike block-based portable chests that bug near walls or place endless copies, ExtraEnderPocket gives you a non-placeable custom item.\n\nRight-click in the Overworld, Nether, or End to open portable storage cleanly.",
            "es": "Item no colocable que abre tu almacenamiento portátil con clic derecho en cualquier dimensión sin poner bloques infinitos.",
            "de": "Nicht platzierbares Item für sofortiges tragbares Inventar per Rechtsklick in jeder Dimension.",
        },
        "features": {
            "fr": ["Impossible à poser comme bloc par erreur", "Fonctionne dans l'Overworld, le Nether et l'End", "Donnable instantanément par commande"],
            "en": ["Cannot be placed as a block by accident", "Works across Overworld, Nether, and End", "Clean command distribution"],
            "es": ["No se puede colocar como bloque por error", "Funciona en Overworld, Nether y End", "Fácil de entregar por comando"],
            "de": ["Kann nicht versehentlich platziert werden", "Funktioniert in Overworld, Nether und End", "Schnell per Befehl erhältlich"],
        },
        "cmds": ["/function extraenderpocket:give", "/function extraenderpocket:disable", "/function extraenderpocket:enable"],
    },
    {
        "id": "ExtraStackUnlocker",
        "cat": "utility",
        "ns": "extrastackunlocker",
        "desc": {
            "fr": "Débloque la taille des stacks jusqu'à 64 ou 99 (perles d'ender, potions, livres enchantés, totems, etc.).",
            "en": "Unlocks stack sizes up to 64 or 99 for Ender Pearls, Potions, Enchanted Books, Totems, and more.",
            "es": "Desbloquea el tamaño de stack hasta 64 o 99 para perlas, pociones, libros encantados y tótems.",
            "de": "Erhöht Stack-Größen auf bis zu 64 oder 99 für Enderperlen, Tränke, verzauberte Bücher und Totems.",
        },
        "long_desc": {
            "fr": "Fini les inventaires saturés par des items artificiellement limités à 1 ou 16 ! ExtraStackUnlocker augmente automatiquement la capacité max_stack_size des perles de l'End, boules de neige, œufs, potions, livres enchantés, totems d'immortalité, seaux et bateaux à 64 (par défaut) ou 99.\n\nChangez de limite instantanément en jeu entre 16, 64 et 99 sans relancer le serveur.",
            "en": "Stop running out of inventory space from 1-stack or 16-stack vanilla limits. ExtraStackUnlocker automatically upgrades max stack capacity for Ender Pearls, Potions, Enchanted Books, Totems, Snowballs, Buckets, and Signs up to 64 (default) or 99.\n\nSwitch presets live between 16, 64, and 99 anytime.",
            "es": "Aumenta el tamaño máximo de stack a 64 o 99 para perlas, pociones, libros encantados y tótems con presets configurables.",
            "de": "Hebt das Stack-Limit für Enderperlen, Tränke, verzauberte Bücher und Totems auf 64 oder 99 an.",
        },
        "features": {
            "fr": ["Presets rapides : 16, 64 ou 99 (max vanilla 1.20.5+)", "Appliqué automatiquement dans l'inventaire", "Fonctionne sur Ender Pearls, Potions, Totems, Seaux..."],
            "en": ["Quick presets: 16, 64, or 99 (1.20.5+ vanilla cap)", "Automatically applied in hotbar & offhand", "Works on Ender Pearls, Potions, Totems, Buckets..."],
            "es": ["Modos rápidos: 16, 64 o 99 (límite vanilla)", "Se aplica automáticamente al inventario", "Funciona con perlas, pociones, tótems, cubos..."],
            "de": ["Presets: 16, 64 oder 99 (Vanilla-Limit)", "Automatisch im Inventar angewendet", "Für Enderperlen, Tränke, Totems, Eimer..."],
        },
        "cmds": ["/function extrastackunlocker:set_64", "/function extrastackunlocker:set_99", "/function extrastackunlocker:set_16"],
    },
    {
        "id": "ExtraMineableSpawner",
        "cat": "utility",
        "ns": "extramineablespawner",
        "desc": {
            "fr": "Permet de miner les spawners de monstres et de les récupérer tout en conservant le mob à l'intérieur.",
            "en": "Allows mining Monster Spawners and keeping their mob type when placed back down.",
            "es": "Permite picar spawners conservando el tipo de mob al volver a colocarlos.",
            "de": "Ermöglicht das Abbauen von Spawnern unter Beibehaltung des Mob-Typs.",
        },
        "long_desc": {
            "fr": "Déplacez les donjons trouvés sous terre jusque dans vos bases et usines à XP ! ExtraMineableSpawner vous permet de récupérer les spawners à la pioche tout en préservant les données internes de la créature générée afin qu'ils continuent de fonctionner une fois replacés.",
            "en": "Relocate dungeon spawners safely to your base XP farms. ExtraMineableSpawner preserves the spawner's SpawnData entity NBT when mined with a pickaxe so it keeps spawning the exact same mob when placed back down.",
            "es": "Recoge spawners con tu pico y colócalos en tu base conservando el mob exacto que generaban.",
            "de": "Baue Monster-Spawner mit der Spitzhacke ab und platziere sie an einem beliebigen Ort samt Mob-Typ neu.",
        },
        "features": {
            "fr": ["Conserve les données SpawnData du mob", "Fonctionne proprement à la pioche", "Compatible 1.16 à 26.2+"],
            "en": ["Preserves mob SpawnData / block entity data", "Works cleanly with pickaxes", "Supports 1.16 through 26.2+"],
            "es": ["Conserva los datos del mob del spawner", "Funciona con picos", "Compatible 1.16 a 26.2+"],
            "de": ["Behält Mob-Daten beim Abbau bei", "Funktioniert mit Spitzhacken", "Unterstützt 1.16 bis 26.2+"],
        },
        "cmds": ["/function extramineablespawner:disable", "/function extramineablespawner:enable", "/function extramineablespawner:status"],
    },
    {
        "id": "ExtraSleepAnytime",
        "cat": "survival",
        "ns": "extrasleepanytime",
        "desc": {
            "fr": "Cliquez sur un lit à tout moment (même en plein jour) pour passer directement une journée complète.",
            "en": "Click a bed at any time (even during the day) to skip a full Minecraft day (+24000 ticks) and clear weather.",
            "es": "Haz clic en una cama a cualquier hora (incluso de día) para avanzar un día completo.",
            "de": "Klicke jederzeit auf ein Bett (auch tagsüber), um einen ganzen Tag (+24000 Ticks) zu überspringen.",
        },
        "long_desc": {
            "fr": "Plus besoin d'attendre la tombée de la nuit ou un orage pour avancer le temps, faire pousser vos cultures ou obtenir un nouveau cycle de villageois ! Un simple clic sur un lit à n'importe quelle heure — même à midi — fait instantanément avancer l'horloge d'une journée complète (+24 000 ticks) et dissipe la pluie.",
            "en": "Skip ahead whenever you need without waiting for sunset. Clicking any bed—even in broad daylight—immediately advances the world clock by a full day (+24,000 ticks), clears rain and storms, and resets phantom insomnia.",
            "es": "Avanza un día completo (+24000 ticks) y despeja el clima con solo hacer clic en una cama, incluso de día.",
            "de": "Überspringe per Bettklick zu jeder Tageszeit einen ganzen Tag (+24.000 Ticks) inklusive Wetterklärung.",
        },
        "features": {
            "fr": ["Passe +24000 ticks même en plein jour", "Dégage automatiquement la pluie et les orages", "Règle playersSleepingPercentage à 0"],
            "en": ["Advances +24000 ticks even during daytime", "Automatically clears rain and thunderstorms", "Sets playersSleepingPercentage to 0"],
            "es": ["Avanza +24000 ticks incluso de día", "Despeja lluvia y tormentas", "Configura playersSleepingPercentage en 0"],
            "de": ["Überspringt +24000 Ticks auch am Tag", "Klärt Regen und Gewitter automatisch", "Setzt playersSleepingPercentage auf 0"],
        },
        "cmds": ["/function extrasleepanytime:disable", "/function extrasleepanytime:enable", "/function extrasleepanytime:status"],
    },
    {
        "id": "ExtraNoLocateBar",
        "cat": "survival",
        "ns": "extranolocatebar",
        "desc": {
            "fr": "Désactive automatiquement la Locator Bar multijoueur ajoutée en Minecraft 1.21.6+.",
            "en": "Automatically disables the 1.21.6+ multiplayer Locator Bar by default.",
            "es": "Desactiva automáticamente la barra localizadora multijugador de la 1.21.6+.",
            "de": "Deaktiviert standardmäßig die Multiplayer-Locator-Bar ab Version 1.21.6+.",
        },
        "long_desc": {
            "fr": "Préservez le secret de vos bases secrètes et l'équité des chasses à l'homme en multijoueur ! ExtraNoLocateBar désactive automatiquement la gamerule de Locator Bar ajoutée dans Minecraft 1.21.6+ (gérant à la fois locatorBar et locator_bar selon la version).",
            "en": "Keep hidden bases secret on survival SMPs and UHC servers. ExtraNoLocateBar automatically turns off the 1.21.6+ player Locator Bar gamerule on startup (supporting both locatorBar and locator_bar names).",
            "es": "Mantén ocultas tus bases en servidores multijugador desactivando automáticamente la Locator Bar desde 1.21.6+.",
            "de": "Schützt geheime Basen im Multiplayer durch automatisches Deaktivieren der Locator Bar ab 1.21.6+.",
        },
        "features": {
            "fr": ["Gère locatorBar et locator_bar automatiquement", "Idéal pour serveurs PvP / UHC / Survie secrète", "Réactivable à tout moment par commande"],
            "en": ["Handles both locatorBar and locator_bar gamerules", "Great for PvP, UHC, and hidden-base SMPs", "Re-enable anytime via command"],
            "es": ["Compatible con locatorBar y locator_bar", "Ideal para servidores PvP y survival", "Reversible en cualquier momento"],
            "de": ["Unterstützt locatorBar und locator_bar", "Ideal für PvP- und Survival-Server", "Jederzeit wieder aktivierbar"],
        },
        "cmds": ["/function extranolocatebar:disable", "/function extranolocatebar:enable", "/function extranolocatebar:status"],
    },
    {
        "id": "ExtraWorldHeight",
        "cat": "world",
        "ns": "extraworldheight",
        "desc": {
            "fr": "Étend la hauteur de construction de Y=-2032 à Y=+2031 (4064 blocs) avec portée de pose configurable.",
            "en": "Expands Overworld build height from Y=-2032 to Y=+2031 (4064 blocks) with configurable block reach.",
            "es": "Expande el límite de construcción de Y=-2032 a Y=+2031 (4064 bloques) y añade alcance configurable.",
            "de": "Erweitert die Bauhöhe von Y=-2032 bis Y=+2031 (4064 Blöcke) mit einstellbarer Reichweite.",
        },
        "long_desc": {
            "fr": "Repoussez les limites architecturales de Minecraft au maximum technique autorisé par les dimensions datapacks ! ExtraWorldHeight débloque une plage totale de 4 064 blocs en hauteur dans l'Overworld (de Y = -2032 jusqu'à Y = +2031) tout en ajoutant des commandes pratiques pour étendre la portée de construction des joueurs (8, 12 ou 20 blocs).",
            "en": "Push vertical megabuilds to Minecraft's maximum datapack dimension limits. ExtraWorldHeight unlocks Y=-2032 up to Y=+2031 (4,064 vertical blocks) and adds optional block-interaction reach presets (8, 12, or 20 blocks) for effortless towering builds.",
            "es": "Construye desde Y=-2032 hasta Y=+2031 (4064 bloques totales) e incluye comandos para ampliar el alcance de construcción.",
            "de": "Erweitert die Overworld-Bauhöhe auf maximal mögliche 4.064 Blöcke (Y=-2032 bis +2031) inklusive einstellbarer Baureichweite.",
        },
        "features": {
            "fr": ["Limites maximales vanilla : min_y = -2032, max = +2031", "Portée de pose de blocs réglable (8, 12, 20 blocs)", "Conçu pour les mondes 1.18 – 26.2+"],
            "en": ["Maximum vanilla dimension bounds: Y=-2032 to +2031", "Configurable block reach presets (8, 12, 20 blocks)", "Built for 1.18 – 26.2+ worlds"],
            "es": ["Límites máximos vanilla: Y=-2032 a +2031", "Alcance de bloques configurable (8, 12, 20)", "Compatible con mundos 1.18 – 26.2+"],
            "de": ["Maximale Vanilla-Grenzen: Y=-2032 bis +2031", "Einstellbare Blockreichweite (8, 12, 20)", "Für Welten von 1.18 – 26.2+"],
        },
        "cmds": ["/function extraworldheight:reach_8", "/function extraworldheight:reach_12", "/function extraworldheight:reach_20", "/function extraworldheight:reach_default"],
    },
    {
        "id": "ExtraCraftRecipes",
        "cat": "world",
        "ns": "extracraftrecipes",
        "desc": {
            "fr": "Ajoute 23 recettes endgame exigeantes (Élytres, Trident, Totem, Spawner...) dans le livre de recettes.",
            "en": "Adds 23 challenging endgame recipes (Elytra, Trident, Totem, Spawner...) unlocked in the Crafting Table book.",
            "es": "Añade 23 recetas endgame difíciles (Elytra, Tridente, Tótem, Spawner...) visibles en la mesa de crafteo.",
            "de": "Fügt 23 anspruchsvolle Endgame-Rezepte (Elytra, Dreizack, Totem, Spawner...) direkt im Rezeptbuch hinzu.",
        },
        "long_desc": {
            "fr": "Rendez fabricables les objets rares non-craftables de Minecraft sans casser l'économie du jeu ! ExtraCraftRecipes ajoute 23 recettes complexes équilibrées (Élytres, Trident, Totem d'immortalité, Pomme dorée enchantée, Spawner, Deepslate renforcée, Améthyste bourgeonnante, Disques...) qui se débloquent automatiquement dans votre livre de recettes dès la connexion.\n\nToutes les grilles 3×3 détaillées sont visibles directement ci-dessous ou via /function extracraftrecipes:list.",
            "en": "Make rare uncraftable treasures obtainable through true endgame progression without breaking server balance. ExtraCraftRecipes adds 23 high-tier recipes (Elytra, Trident, Totem of Undying, Enchanted Golden Apple, Spawner, Buds, Music Discs...) that auto-unlock in the Crafting Table recipe book for every player.\n\nInspect all visual 3×3 crafting grids directly below or in-game.",
            "es": "Añade 23 recetas endgame equilibradas (Elytra, Tridente, Tótem, Spawner, Discos...) desbloqueadas automáticamente en el libro de recetas.",
            "de": "23 anspruchsvolle Endgame-Rezepte für seltene Items, automatisch im Werkbank-Rezeptbuch freigeschaltet.",
        },
        "features": {
            "fr": ["Déblocage automatique dans le livre de recettes", "23 recettes endgame exigeantes et équilibrées", "Visuels 3×3 complets et commande d'aide in-game"],
            "en": ["Auto-unlocked in the Crafting Table Recipe Book", "23 balanced endgame recipes", "Visual 3×3 recipe grids & in-game help command"],
            "es": ["Desbloqueadas automáticamente en el libro de recetas", "23 recetas endgame equilibradas", "Incluye comando /function extracraftrecipes:list"],
            "de": ["Automatisch im Rezeptbuch freigeschaltet", "23 ausgewogene Endgame-Rezepte", "Inklusive /function extracraftrecipes:list Befehl"],
        },
        "cmds": ["/function extracraftrecipes:list", "/function extracraftrecipes:enable", "/function extracraftrecipes:disable"],
        "crafts_html": """
        <div class="crafts-gallery">
          <img src="../assets/crafts/crafts_overview.png" alt="Overview of all 3x3 crafting recipes" class="craft-overview-img">
          <div class="craft-grid-cards">
            <img src="../assets/crafts/elytra.png" alt="Elytra recipe">
            <img src="../assets/crafts/trident.png" alt="Trident recipe">
            <img src="../assets/crafts/totem_of_undying.png" alt="Totem of Undying recipe">
            <img src="../assets/crafts/enchanted_golden_apple.png" alt="Enchanted Golden Apple recipe">
            <img src="../assets/crafts/spawner.png" alt="Monster Spawner recipe">
            <img src="../assets/crafts/budding_amethyst.png" alt="Budding Amethyst recipe">
            <img src="../assets/crafts/reinforced_deepslate.png" alt="Reinforced Deepslate recipe">
            <img src="../assets/crafts/saddle.png" alt="Saddle recipe">
            <img src="../assets/crafts/name_tag.png" alt="Name Tag recipe">
            <img src="../assets/crafts/bell.png" alt="Bell recipe">
            <img src="../assets/crafts/cobweb.png" alt="Cobweb recipe">
            <img src="../assets/crafts/music_disc_cat.png" alt="Music Disc recipe pattern">
          </div>
        </div>""",
    },
]

TEXTURES = [
    {
        "id": "HyperXray",
        "name": "HyperXray",
        "slug": "hyperxray",
        "cat": "utility",
        "desc": {
            "fr": "X-Ray haute visibilité : minerais détourés en couleur, grottes en wireframe fin, fullbright natif et compatibilité Sodium.",
            "en": "High-visibility X-Ray with colored ore outlines, subtle cave wireframes, native fullbright, and Sodium compatibility.",
            "es": "X-Ray limpio con contornos de minerales, cuevas wireframe, fullbright y compatibilidad con Sodium.",
            "de": "Klares X-Ray mit Erzkonturen, Höhlen-Wireframes, Fullbright und Sodium-Kompatibilität.",
        },
        "long_desc": {
            "fr": "HyperXray offre une vision souterraine claire sans transformer votre jeu en bouillie illisible. Tous les minerais, débris antiques, améthystes et blocs de stockage conservent leurs textures officielles Minecraft agrémentées d'une bordure colorée nette d'un pixel.\n\nLes blocs de terrain classiques (stone, deepslate, dirt, netherrack, end stone) apparaissent en wireframe ultra-fin (0,35 px) au contact de l'air afin de toujours voir où vous marchez et de repérer les grottes naturelles. Compatible Vanilla 1.21.2+ (light_emission natif), Sodium et OptiFine sans shader conflictuel.",
            "en": "HyperXray delivers clean underground visibility without turning Minecraft into a messy wireframe blur. Ores, Ancient Debris, Amethyst, and storage blocks keep official textures highlighted with distinct 1px colored borders.\n\nSolid terrain touching air renders as a crisp 0.35px cave wireframe so you always know where you are walking and spot open caverns clearly. Works seamlessly on Vanilla, Sodium, and OptiFine across 1.8 – 26.2+.",
            "es": "HyperXray mantiene las texturas oficiales con bordes de color en minerales, cuevas en wireframe fino para ver por dónde caminas y soporte nativo para Sodium.",
            "de": "HyperXray kombiniert offizielle Erztexturen mit farbigen 1px-Umrissen, feinen Höhlen-Wireframes zur Orientierung und voller Sodium- sowie OptiFine-Kompatibilität.",
        },
        "features": {
            "fr": ["Textures vanilla + bordures colorées par minerai", "Wireframe fin 0,35 px révélant les grottes et sols", "Fullbright natif light_emission (1.21.2+) + lightmaps OptiFine", "Eau translucide & lave cerclée d'orange pour repérer les dangers", "100 % compatible Sodium, Lunar Client, Vanilla et OptiFine"],
            "en": ["Vanilla ore textures with distinct 1px colored outlines", "0.35px terrain & cave wireframes for safe navigation", "Native light_emission fullbright (1.21.2+) + OptiFine lightmaps", "Clear water & orange-rimmed translucent lava", "Zero core shader conflicts — works with Sodium & OptiFine"],
            "es": ["Texturas vanilla con bordes de colores por mineral", "Wireframe de 0.35 px para cuevas y suelo", "Fullbright nativo + OptiFine", "Agua y lava translúcidas", "Compatible con Sodium y OptiFine"],
            "de": ["Vanilla-Texturen mit farbigen Erzrändern", "0,35 px Höhlen- und Boden-Wireframes", "Natives Fullbright + OptiFine Lightmaps", "Klares Wasser & orange umrandete Lava", "Voll kompatibel mit Sodium und OptiFine"],
        },
        "cmds": ["No commands needed — activate in Options → Resource Packs (supports 1.8 – 26.2+)"],
        "table_html": """
        <table class="mc-table">
          <thead><tr><th>Ore / Block</th><th>Outline Color</th></tr></thead>
          <tbody>
            <tr><td>Diamond Ore &amp; Deepslate Diamond</td><td>Cyan</td></tr>
            <tr><td>Emerald Ore &amp; Deepslate Emerald</td><td>Bright Green</td></tr>
            <tr><td>Gold Ore / Nether Gold / Gilded Blackstone</td><td>Gold</td></tr>
            <tr><td>Ancient Debris</td><td>Amber Orange</td></tr>
            <tr><td>Iron Ore &amp; Raw Iron Block</td><td>Warm Peach</td></tr>
            <tr><td>Redstone / Lapis / Coal / Copper / Quartz</td><td>Crimson / Royal Blue / Silver / Copper / White</td></tr>
            <tr><td>Amethyst Block &amp; Budding Amethyst</td><td>Violet</td></tr>
          </tbody>
        </table>""",
    },
    {
        "id": "HyperFonts",
        "name": "HyperFonts",
        "slug": "hyperfonts",
        "cat": "utility",
        "desc": {
            "fr": "8 polices lissées (MinecraftHD, PvP Cyberpunk, Roboto, Arial, Handwriting...) avec symboles serveurs 4x HD.",
            "en": "8 smoothed custom fonts (MinecraftHD, Cyberpunk PvP, Roboto, Arial, Handwriting...) with 4x HD server symbols.",
            "es": "8 fuentes suavizadas (MinecraftHD, PvP Cyberpunk, Roboto, Arial...) y símbolos de servidor 4x HD.",
            "de": "8 geglättete Schriftarten (MinecraftHD, PvP, Roboto, Arial...) mit 4x HD Server-Symbolen.",
        },
        "long_desc": {
            "fr": "Donnez un coup de neuf complet à votre chat, votre HUD et vos menus sans jamais casser les serveurs multijoueurs ! HyperFonts propose 8 styles soigneusement lissés : MinecraftHD, PvP Cyberpunk, CyberHUD, Roboto, Arial, Handwriting, Rounded et SpaceTech — ou l'archive AllInOne réunissant les 8.\n\nTous les symboles vanilla essentiels utilisés par les serveurs (❤ ★ ⚔ ☠ ⛏ ✔ ✘ ⚡ ☀ ❄ ♫ ░ ▒ ▓) ont été agrandis en 4× Scale2x en blanc pur colorable afin que les codes couleurs (§c, §a, §e) et grades s'affichent sans aucun bug ni carré manquant.",
            "en": "Upgrade Minecraft typography across chat, scoreboards, and menus without breaking server formatting. HyperFonts ships 8 smoothed font styles—MinecraftHD, PvP Cyberpunk, CyberHUD, Roboto, Arial, Handwriting, Rounded, and SpaceTech—plus an AllInOne pack.\n\nAll essential vanilla BMP symbols used by servers are preserved in 4x Scale2x tintable pure white, with zero-width variation selectors so pasted emojis never leave ugly missing-glyph boxes.",
            "es": "8 tipografías suavizadas para chat, menús y PvP conservando todos los símbolos y emojis usados en servidores multijugador.",
            "de": "8 geglättete Schriftstile für Chat und HUD inklusive 4x-Scale2x-Symbolen für volle Multiplayer-Kompatibilität.",
        },
        "features": {
            "fr": ["8 styles inclus (MinecraftHD, PvP Cyberpunk, Roboto, Arial, Handwriting, Rounded, CyberHUD, SpaceTech)", "Symboles et émojis vanilla en 4× Scale2x blanc pur", "Sélecteurs invisibles (U+FE0E/FE0F) gérés sans bugs", "Versions Modernes (1.20–26.2+) & Legacy (1.8–1.12.2)"],
            "en": ["8 distinct styles (MinecraftHD, PvP Cyberpunk, Roboto, Arial, Handwriting, Rounded, CyberHUD, SpaceTech)", "4x Scale2x pure-white tintable vanilla server symbols", "Unicode emojis & zero-width variation selectors supported", "Modern (1.20–26.2+) & Legacy (1.8–1.12.2) builds"],
            "es": ["8 estilos incluidos en AllInOne o por separado", "Símbolos vanilla 4x HD compatibles con colores de servidor", "Soporte para emojis Unicode", "Versiones 1.8 hasta 26.2+"],
            "de": ["8 Stile enthalten (einzeln oder AllInOne)", "4x Scale2x Server-Symbole mit Farbcode-Support", "Unicode-Emoji-Unterstützung", "Für 1.8 bis 26.2+"],
        },
        "cmds": ["AllInOne registers hyperfonts:<style> fonts; single packs replace default font directly."],
        "table_html": """
        <table class="mc-table">
          <thead><tr><th>Font Archive</th><th>Base Typography</th><th>Style</th></tr></thead>
          <tbody>
            <tr><td>HyperFonts-MinecraftHD.zip</td><td>Pixelify Sans</td><td>Crisp upgraded Minecraft HD pixel look</td></tr>
            <tr><td>HyperFonts-PvP.zip</td><td>Oxanium</td><td>Angular Cyberpunk esports HUD style</td></tr>
            <tr><td>HyperFonts-CyberHUD.zip</td><td>Orbitron</td><td>Futuristic sci-fi display font</td></tr>
            <tr><td>HyperFonts-Roboto.zip / Arial.zip</td><td>Roboto / Arimo</td><td>Clean modern readable UI &amp; chat</td></tr>
            <tr><td>HyperFonts-Handwriting.zip / Rounded.zip / SpaceTech.zip</td><td>Patrick Hand / Fredoka / Space Grotesk</td><td>Notebook, soft rounded &amp; geometric tech</td></tr>
          </tbody>
        </table>""",
        "extra_html": '<div style="margin-top:16px;"><img src="../assets/hyperfonts_preview.png" alt="HyperFonts styles preview" class="craft-overview-img"></div>',
    },
    {
        "id": "HyperBetterGrass",
        "name": "HyperBetterGrass",
        "slug": "hyperbettergrass",
        "cat": "world",
        "desc": {
            "fr": "Style Fast Better Grass étendu à l'Overworld et au Nether (Nylium Crimson/Warped) avec textures 100 % vanilla.",
            "en": "Fast Better Grass style extended across Overworld blocks and Nether Nylium using pure vanilla textures.",
            "es": "Estilo Fast Better Grass extendido al Overworld y Nether usando texturas 100 % vanilla.",
            "de": "Fast-Better-Grass-Stil für Overworld und Nether-Nylium mit reinen Vanilla-Texturen.",
        },
        "long_desc": {
            "fr": "Obtenez l'herbe continue style Fast Better Grass sans mod lourd ni OptiFine ! HyperBetterGrass utilise uniquement des modèles de blocs JSON optimisés et les propres textures de votre jeu (ou de votre texture pack principal), étendant les faces supérieures vers les côtés.\n\nCouvre la Grass Block (teinte selon le biome), Neige, Podzol, Mycélium, Dirt Path, Farmland sèche/humide ainsi que le Crimson Nylium et le Warped Nylium du Nether.",
            "en": "Enjoy seamless Better Grass visuals in pure Vanilla and Sodium with zero performance loss. HyperBetterGrass applies clean single-element JSON block models using vanilla textures so it automatically inherits whatever resource pack sits underneath it.\n\nCovers Overworld terrain (Grass, Snowy Grass, Podzol, Mycelium, Dirt Path, Farmland) plus Nether Crimson and Warped Nylium.",
            "es": "Disfruta del efecto Fast Better Grass en Vanilla y Sodium usando modelos JSON ligeros en Overworld y Nether.",
            "de": "Nahtloses Better Grass in Vanilla und Sodium ohne Performanceverlust — für Overworld-Gras, Pfade, Felder und Nether-Nylium.",
        },
        "features": {
            "fr": ["100 % textures vanilla héritées — compatible tout pack en dessous", "Overworld : Grass, Neige, Podzol, Mycélium, Path & Farmland", "Nether : Crimson Nylium & Warped Nylium", "Zero impact FPS sur Vanilla, Sodium, OptiFine et Forge"],
            "en": ["Pure vanilla textures — inherits underlying resource packs", "Overworld: Grass, Snow, Podzol, Mycelium, Dirt Path & Farmland", "Nether: Crimson Nylium & Warped Nylium", "High FPS on Vanilla, Sodium, OptiFine & Forge"],
            "es": ["Compatible con cualquier pack debajo", "Cubre Overworld y Nylium del Nether", "Máximo rendimiento en Vanilla y Sodium"],
            "de": ["Reine Vanilla-Texturen, kombinierbar mit jedem Pack", "Overworld + Nether Nylium abgedeckt", "Volle FPS unter Vanilla und Sodium"],
        },
        "cmds": ["Place HyperBetterGrass ABOVE other resource packs to inherit custom grass textures."],
        "table_html": """
        <table class="mc-table">
          <thead><tr><th>Block</th><th>Top &amp; Sides</th><th>Bottom</th></tr></thead>
          <tbody>
            <tr><td>Grass Block</td><td>grass_block_top (biome tinted)</td><td>Dirt</td></tr>
            <tr><td>Snowy Grass / Podzol / Mycelium</td><td>Top texture extended to sides</td><td>Dirt</td></tr>
            <tr><td>Dirt Path &amp; Farmland (Dry / Moist)</td><td>Top texture extended (15 px height preserved)</td><td>Dirt</td></tr>
            <tr><td>Crimson Nylium &amp; Warped Nylium</td><td>Crimson / Warped top texture on sides</td><td>Netherrack</td></tr>
          </tbody>
        </table>""",
    },
]

CSS = """
:root {
  --bg: #141517;
  --bg-pattern: rgba(255, 255, 255, 0.025);
  --surface: #1c1e21;
  --surface-2: #25282c;
  --header-bg: rgba(20, 21, 23, 0.96);
  --border: #32363d;
  --text: #f0f2f5;
  --muted: #9da4b0;
  --mc-green: #3c8527;
  --mc-green-hi: #52a535;
  --mc-green-lo: #29611a;
  --hero-bg: #191b1e;
}
[data-theme="light"] {
  --bg: #eeede9;
  --bg-pattern: rgba(0, 0, 0, 0.035);
  --surface: #ffffff;
  --surface-2: #e4e2dc;
  --header-bg: rgba(246, 245, 242, 0.96);
  --border: #cfcdc6;
  --text: #181a1d;
  --muted: #565c66;
  --hero-bg: #e2e0da;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: "Segoe UI", "Noto Sans", system-ui, -apple-system, sans-serif;
  background-color: var(--bg);
  background-image:
    linear-gradient(90deg, var(--bg-pattern) 1px, transparent 1px),
    linear-gradient(180deg, var(--bg-pattern) 1px, transparent 1px);
  background-size: 32px 32px;
  color: var(--text);
  line-height: 1.55;
  transition: background-color 0.2s ease, color 0.2s ease;
}
a { color: inherit; text-decoration: none; }
.container { max-width: 1200px; margin: 0 auto; padding: 0 22px; }

/* Header (Mojang minimalist charcoal bar, NO site icon) */
.site-header {
  position: sticky; top: 0; z-index: 60;
  background: var(--header-bg);
  border-bottom: 1px solid var(--border);
  backdrop-filter: blur(8px);
}
.header-inner {
  display: flex; align-items: center; justify-content: space-between;
  gap: 18px; min-height: 64px; flex-wrap: wrap;
}
.brand {
  font-weight: 900; font-size: 1.28rem; letter-spacing: 0.09em;
  text-transform: uppercase;
  text-shadow: 0 2px 0 rgba(0,0,0,0.22);
}
.nav-links { display: flex; align-items: center; gap: 26px; font-weight: 700; font-size: 0.92rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); }
.nav-links a:hover, .nav-links a:focus-visible { color: var(--text); }
.header-tools { display: flex; align-items: center; gap: 10px; }

.theme-btn {
  display: inline-flex; align-items: center; gap: 7px;
  background: var(--surface-2); color: var(--text);
  border: 1px solid var(--border); border-radius: 6px;
  padding: 7px 12px; font-weight: 700; font-size: 0.85rem;
  cursor: pointer; transition: border-color 0.15s ease, background 0.15s ease;
}
.theme-btn:hover { border-color: var(--mc-green-hi); }
.theme-btn svg { width: 16px; height: 16px; flex-shrink: 0; }

/* Crisp Minecraft / Mojang Buttons */
.mc-btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 11px 20px; font-weight: 800; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.05em;
  background: var(--mc-green); color: #ffffff;
  border-top: 2px solid var(--mc-green-hi);
  border-left: 2px solid var(--mc-green-hi);
  border-right: 2px solid var(--mc-green-lo);
  border-bottom: 3px solid var(--mc-green-lo);
  border-radius: 4px;
  cursor: pointer; transition: transform 0.12s ease, background 0.12s ease;
}
.mc-btn:hover { background: #479b2f; transform: translateY(-1px); }
.mc-btn:active { transform: translateY(1px); }
.mc-btn-outline {
  background: transparent; color: var(--text);
  border: 2px solid var(--mc-green); padding: 7px 14px; font-size: 0.8rem;
}
.mc-btn-outline:hover { background: var(--mc-green); color: #fff; transform: none; }
.mc-btn-secondary {
  background: var(--surface-2); color: var(--text);
  border: 1px solid var(--border); border-bottom: 3px solid var(--border);
}
.mc-btn-secondary:hover { background: var(--border); }

/* Hero (Mojang matte block-grid backdrop + right animated showcase) */
.hero {
  background-color: var(--hero-bg);
  background-image:
    linear-gradient(90deg, var(--bg-pattern) 2px, transparent 2px),
    linear-gradient(180deg, var(--bg-pattern) 2px, transparent 2px);
  background-size: 48px 48px;
  border-bottom: 1px solid var(--border);
  padding: 52px 0;
}
.hero-grid {
  display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 36px; align-items: center;
}
@media (max-width: 860px) { .hero-grid { grid-template-columns: 1fr; text-align: center; } .hero-actions { justify-content: center; } }
.hero h1 {
  font-size: clamp(1.9rem, 3.8vw, 2.85rem);
  margin: 0 0 12px; line-height: 1.08; font-weight: 900; letter-spacing: 0.02em;
}
.hero p { max-width: 560px; color: var(--muted); font-size: 1.04rem; margin: 0 0 24px; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 12px; }

/* Animated showcase widget on Hero right */
.hero-showcase {
  display: flex; align-items: center; justify-content: center;
  position: relative; min-height: 220px;
}
.showcase-frame {
  position: relative; width: 290px; padding: 22px;
  background: var(--surface); border: 2px solid var(--border); border-radius: 12px;
  box-shadow: 0 18px 36px rgba(0, 0, 0, 0.28);
  transform: perspective(700px) rotateY(-8deg) rotateX(4deg);
  animation: heroFloat 4.6s ease-in-out infinite;
}
@keyframes heroFloat {
  0%, 100% { transform: perspective(700px) rotateY(-8deg) rotateX(4deg) translateY(0px); }
  50% { transform: perspective(700px) rotateY(-4deg) rotateX(2deg) translateY(-10px); }
}
.showcase-top { display: flex; align-items: center; gap: 14px; margin-bottom: 14px; }
.showcase-top img { width: 58px; height: 58px; border-radius: 12px; animation: pulseSpin 6s ease-in-out infinite; }
@keyframes pulseSpin {
  0%, 100% { transform: scale(1) rotate(0deg); }
  50% { transform: scale(1.06) rotate(4deg); }
}
.showcase-title { font-weight: 900; font-size: 1.05rem; }
.showcase-sub { font-size: 0.8rem; color: var(--muted); }
.showcase-bars { display: flex; flex-direction: column; gap: 8px; }
.showcase-bar {
  display: flex; align-items: center; justify-content: space-between;
  background: var(--surface-2); border: 1px solid var(--border);
  padding: 7px 11px; border-radius: 6px; font-size: 0.8rem; font-weight: 700;
}
.showcase-dot { width: 9px; height: 9px; border-radius: 50%; background: var(--mc-green-hi); animation: blinkDot 2.2s infinite; }
@keyframes blinkDot { 0%, 100% { opacity: 1; } 50% { opacity: 0.35; } }

/* Search & Modrinth-style Category Filter Pills with Pictograms */
.section { padding: 42px 0; }
.section-head { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; flex-wrap: wrap; margin-bottom: 18px; }
.section-head h2 { margin: 0; font-size: 1.65rem; font-weight: 800; }
.controls-bar {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 14px; margin-bottom: 24px;
  display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between;
}
.search-wrap { position: relative; flex: 1; min-width: 240px; }
.search-wrap svg { position: absolute; left: 12px; top: 50%; transform: translateY(-50%); width: 16px; height: 16px; color: var(--muted); pointer-events: none; }
.search-input {
  width: 100%; background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 8px; padding: 10px 14px 10px 36px; font-size: 0.94rem;
}
.search-input:focus { outline: 2px solid var(--mc-green-hi); border-color: transparent; }
.filter-pills { display: flex; flex-wrap: wrap; gap: 7px; }
.pill {
  display: inline-flex; align-items: center; gap: 7px;
  background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
  border-radius: 8px; padding: 7px 12px; font-weight: 700; font-size: 0.85rem; cursor: pointer;
  transition: background 0.14s ease, color 0.14s ease, border-color 0.14s ease;
}
.pill svg { width: 15px; height: 15px; flex-shrink: 0; }
.pill:hover { color: var(--text); border-color: var(--muted); }
.pill.active { background: var(--mc-green); border-color: var(--mc-green-hi); color: #ffffff; }

/* Cards Grid (Modrinth neutral dark/light tiles + single Download button) */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(285px, 1fr)); gap: 18px; }
.card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 18px; display: flex; flex-direction: column; gap: 14px;
  transition: transform 0.14s ease, border-color 0.14s ease, box-shadow 0.14s ease;
}
.card:hover { transform: translateY(-2px); border-color: var(--mc-green-hi); box-shadow: 0 8px 20px rgba(0,0,0,0.16); }
.card-head { display: flex; align-items: center; gap: 14px; }
.card-head img { width: 56px; height: 56px; border-radius: 10px; flex-shrink: 0; }
.card-head h3 { margin: 0; font-size: 1.12rem; font-weight: 800; }
.ver-tag { display: inline-block; font-size: 0.75rem; color: var(--muted); font-weight: 600; margin-top: 2px; }
.card p { margin: 0; color: var(--muted); font-size: 0.92rem; flex: 1; }
.card-actions .mc-btn { width: 100%; padding: 10px 14px; font-size: 0.86rem; }
.empty-state {
  display: none; text-align: center; padding: 36px 20px;
  background: var(--surface); border: 1px dashed var(--border); border-radius: 10px;
  color: var(--muted); font-weight: 600;
}

/* Rich Product Page (Larger layout + Download CTA on the right) */
.pack-hero {
  padding: 36px 0; border-bottom: 1px solid var(--border);
  background-color: var(--hero-bg);
  background-image:
    linear-gradient(90deg, var(--bg-pattern) 2px, transparent 2px),
    linear-gradient(180deg, var(--bg-pattern) 2px, transparent 2px);
  background-size: 40px 40px;
}
.pack-hero-inner { display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap; }
.pack-title-row { display: flex; align-items: center; gap: 22px; }
.pack-title-row img { width: 92px; height: 92px; border-radius: 16px; flex-shrink: 0; }
.pack-title-row h1 { margin: 0; font-size: clamp(1.75rem, 3.2vw, 2.55rem); font-weight: 900; }
.pack-tagline { margin: 6px 0 0; color: var(--muted); font-size: 1.02rem; max-width: 650px; }
.pack-cta-right { display: flex; flex-direction: column; align-items: flex-end; gap: 8px; }
.pack-cta-right .mc-btn { padding: 14px 26px; font-size: 0.98rem; }

.detail-grid { display: grid; grid-template-columns: 2.15fr 1fr; gap: 24px; margin-top: 28px; }
@media (max-width: 860px) { .detail-grid { grid-template-columns: 1fr; } .pack-cta-right { align-items: flex-start; } }
.panel { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 24px; margin-bottom: 20px; }
.panel h2 { margin-top: 0; font-size: 1.24rem; font-weight: 800; border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-bottom: 14px; }
.long-desc p { margin: 0 0 12px; color: var(--text); font-size: 0.99rem; line-height: 1.65; }
.long-desc p:last-child { margin-bottom: 0; }
.cmd-list { display: flex; flex-direction: column; gap: 8px; }
.cmd-code {
  display: block; background: var(--surface-2); border: 1px solid var(--border);
  padding: 10px 14px; border-radius: 6px; font-family: Consolas, monospace;
  font-size: 0.9rem; color: var(--mc-green-hi); overflow-x: auto;
}
[data-theme="light"] .cmd-code { color: #256814; }
.mc-table { width: 100%; border-collapse: collapse; margin-top: 14px; font-size: 0.9rem; }
.mc-table th, .mc-table td { border: 1px solid var(--border); padding: 9px 12px; text-align: left; }
.mc-table th { background: var(--surface-2); font-weight: 800; }
.craft-overview-img { width: 100%; border-radius: 8px; border: 1px solid var(--border); margin-bottom: 16px; }
.craft-grid-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 12px; }
.craft-grid-cards img { width: 100%; border-radius: 6px; border: 1px solid var(--border); }
.info-kv { display: flex; justify-content: space-between; gap: 12px; padding: 8px 0; border-bottom: 1px solid var(--border); font-size: 0.9rem; }
.info-kv:last-child { border-bottom: none; }
.info-k { color: var(--muted); font-weight: 600; }
.info-v { font-weight: 700; text-align: right; }

/* Footer with language switcher */
.site-footer {
  border-top: 1px solid var(--border);
  background: var(--surface);
  padding: 26px 0;
  color: var(--muted);
  font-size: 0.9rem;
  margin-top: 44px;
}
.footer-inner {
  display: flex; align-items: center; justify-content: space-between;
  gap: 18px; flex-wrap: wrap;
}
.lang-wrap { display: flex; align-items: center; gap: 10px; }
.lang-select {
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 6px; padding: 6px 11px; font-weight: 600; cursor: pointer;
}
"""


def _norm_search(text: str) -> str:
    return (
        text.lower()
        .replace("œ", "oe")
        .replace("æ", "ae")
    )


def build_data_js() -> str:
    payload = {"ui": UI_I18N, "packs": PACKS, "textures": TEXTURES}
    return f"window.EXTRASURVIVAL_DATA = {json.dumps(payload, ensure_ascii=False)};"


APP_JS = """
(function() {
  const DATA = window.EXTRASURVIVAL_DATA;
  const LANG_KEY = "extrasurvival_lang";
  const THEME_KEY = "extrasurvival_theme";

  function norm(s) {
    return (s || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\\u0300-\\u036f]/g, "")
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
            .split("\\n\\n")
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
"""


def _search_blob(item: dict) -> str:
    parts = [item["id"], item.get("cat", "")]
    for lang in ("fr", "en", "es", "de"):
        parts.append(item["desc"].get(lang, ""))
        parts.append(item.get("long_desc", {}).get(lang, ""))
        parts.extend(item.get("features", {}).get(lang, []))
    return html.escape(" ".join(parts))


def render_header(prefix: str) -> str:
    return f"""
<header class="site-header">
  <div class="container header-inner">
    <a href="{prefix}index.html" class="brand">EXTRASURVIVAL</a>
    <nav class="nav-links" aria-label="Main navigation">
      <a href="{prefix}index.html#datapacks" data-i18n="nav_packs">Datapacks</a>
      <a href="{prefix}index.html#textures" data-i18n="nav_textures">Texture Packs</a>
    </nav>
    <div class="header-tools">
      <button id="theme-toggle" class="theme-btn" type="button" aria-label="Toggle theme"></button>
      <a href="{prefix}packs/extrahypersurvival.html" class="mc-btn mc-btn-outline">ExtraHyperSurvival</a>
    </div>
  </div>
</header>"""


def render_footer() -> str:
    return """
<footer class="site-footer">
  <div class="container footer-inner">
    <p data-i18n="footer_note" style="margin:0;">ExtraSurvival • Built for Minecraft Java Edition. Not affiliated with Mojang or Microsoft.</p>
    <div class="lang-wrap">
      <label for="lang-select" data-i18n="lang_label" style="font-weight:700;">Language</label>
      <select id="lang-select" class="lang-select" aria-label="Select language">
        <option value="fr">Français</option>
        <option value="en">English</option>
        <option value="es">Español</option>
        <option value="de">Deutsch</option>
      </select>
    </div>
  </div>
</footer>"""


def build_index_html() -> str:
    pack_cards = []
    for p in PACKS:
        slug = p["id"].lower()
        pack_cards.append(f"""
        <article class="card dp-card" data-cat="{p['cat']}" data-search="{_search_blob(p)}">
          <div class="card-head">
            <img src="./assets/icons/{p['id']}.png" alt="{p['id']}">
            <div>
              <h3><a href="./packs/{slug}.html">{p['id']}</a></h3>
              <span class="ver-tag">1.16 – 26.2+</span>
            </div>
          </div>
          <p data-pack-desc="{p['id']}">{html.escape(p['desc']['en'])}</p>
          <div class="card-actions">
            <a class="mc-btn" href="./packs/{slug}.html" data-i18n="btn_card_download">Download</a>
          </div>
        </article>""")

    tex_cards = []
    for t in TEXTURES:
        tex_cards.append(f"""
        <article class="card tx-card" data-search="{_search_blob(t)}">
          <div class="card-head">
            <img src="./assets/icons/{t['id']}.png" alt="{t['name']}">
            <div>
              <h3><a href="./textures/{t['slug']}.html">{t['name']}</a></h3>
              <span class="ver-tag">1.8 – 26.2+</span>
            </div>
          </div>
          <p data-pack-desc="{t['id']}">{html.escape(t['desc']['en'])}</p>
          <div class="card-actions">
            <a class="mc-btn" href="./textures/{t['slug']}.html" data-i18n="btn_card_download">Download</a>
          </div>
        </article>""")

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
    <div class="container hero-grid">
      <div>
        <h1 data-i18n="hero_title">UPGRADE YOUR MINECRAFT SURVIVAL</h1>
        <p data-i18n="hero_sub">17 modular datapacks and 3 visual packs, lightweight and server-ready.</p>
        <div class="hero-actions">
          <a href="#datapacks" class="mc-btn" data-i18n="hero_cta">Browse Datapacks</a>
          <a href="#textures" class="mc-btn mc-btn-secondary" data-i18n="hero_textures">Texture Packs</a>
        </div>
      </div>
      <div class="hero-showcase" aria-hidden="true">
        <div class="showcase-frame">
          <div class="showcase-top">
            <img src="./assets/icons/ExtraHyperSurvival.png" alt="">
            <div>
              <div class="showcase-title">ExtraHyperSurvival</div>
              <div class="showcase-sub">All-in-One Modular Suite</div>
            </div>
          </div>
          <div class="showcase-bars">
            <div class="showcase-bar"><span>17 Extra* Datapacks</span><span class="showcase-dot"></span></div>
            <div class="showcase-bar"><span>3 Hyper* Texture Packs</span><span class="showcase-dot"></span></div>
            <div class="showcase-bar"><span>Java 1.16 → 26.2+</span><span class="showcase-dot"></span></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="datapacks" class="section container">
    <div class="controls-bar">
      <div class="search-wrap">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
        <input id="pack-search" class="search-input" type="search" data-i18n-placeholder="search_placeholder" placeholder="Search a pack, feature, or keyword..." aria-label="Search packs">
      </div>
      <div class="filter-pills" role="group" aria-label="Category filters">
        <button class="pill active" data-filter="all">{CAT_SVGS['all']}<span data-i18n="filter_all">All</span></button>
        <button class="pill" data-filter="survival">{CAT_SVGS['survival']}<span data-i18n="filter_survival">Survival</span></button>
        <button class="pill" data-filter="combat">{CAT_SVGS['combat']}<span data-i18n="filter_combat">Combat</span></button>
        <button class="pill" data-filter="drops">{CAT_SVGS['drops']}<span data-i18n="filter_drops">Drops &amp; Loot</span></button>
        <button class="pill" data-filter="utility">{CAT_SVGS['utility']}<span data-i18n="filter_utility">Utility</span></button>
        <button class="pill" data-filter="world">{CAT_SVGS['world']}<span data-i18n="filter_world">World &amp; Crafting</span></button>
      </div>
    </div>
    <div class="grid">
      {''.join(pack_cards)}
    </div>
    <div id="dp-empty" class="empty-state" data-i18n="no_results">No packs match your search.</div>
  </section>

  <section id="textures" class="section container">
    <div class="section-head">
      <div>
        <h2 data-i18n="textures_title">Hyper Texture Packs</h2>
        <p data-i18n="textures_sub" style="color:var(--muted);margin:6px 0 0;">Companion visual resource packs for Minecraft Java Edition.</p>
      </div>
    </div>
    <div class="grid">
      {''.join(tex_cards)}
    </div>
    <div id="tx-empty" class="empty-state" data-i18n="no_results" style="margin-top:16px;">No packs match your search.</div>
  </section>
</main>
{render_footer()}
<script src="./data.js"></script>
<script src="./app.js"></script>
</body>
</html>"""


def _build_product_page(item: dict, kind: str) -> str:
    is_tex = kind == "texture"
    cf_url = (
        f"https://www.curseforge.com/minecraft/texture-packs/{item['slug']}"
        if is_tex
        else f"https://www.curseforge.com/minecraft/data-packs/{item['id']}"
    )
    title = item["name"] if is_tex else item["id"]
    ver_label = "1.8 – 26.2+" if is_tex else "1.16 – 26.2+"
    compat_key = "compat_tex_text" if is_tex else "compat_text"
    install_h_key = "tex_install_h" if is_tex else "install_h"
    fmt_label = "Resource Pack (.zip)" if is_tex else "Datapack (.zip)"
    cmds_html = "".join(f'<code class="cmd-code">{html.escape(c)}</code>' for c in item["cmds"])
    long_html = "".join(f"<p>{html.escape(par)}</p>" for par in item["long_desc"]["en"].split("\n\n"))
    feat_html = "".join(f"<li>{html.escape(f)}</li>" for f in item["features"]["en"])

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
      <a href="../index.html" data-i18n="back_home" style="color:var(--mc-green-hi);font-weight:700;display:inline-block;margin-bottom:14px;">← Back to catalog</a>
      <div class="pack-hero-inner">
        <div class="pack-title-row">
          <img src="../assets/icons/{item['id']}.png" alt="{title}">
          <div>
            <h1>{title}</h1>
            <p id="detail-desc" class="pack-tagline">{html.escape(item['desc']['en'])}</p>
          </div>
        </div>
        <div class="pack-cta-right">
          <a href="{cf_url}" target="_blank" rel="noopener noreferrer" class="mc-btn" data-i18n="btn_download_cf">Download on CurseForge</a>
          <span class="ver-tag">{fmt_label} • {ver_label}</span>
        </div>
      </div>
    </div>
  </section>

  <main class="container detail-grid">
    <div>
      <section class="panel">
        <h2 data-i18n="overview_h">Detailed Overview</h2>
        <div id="detail-long-desc" class="long-desc">{long_html}</div>
        {item.get("extra_html", "")}
        {item.get("crafts_html", "")}
        {item.get("table_html", "")}
      </section>
      <section class="panel">
        <h2 data-i18n="features_h">Key Features</h2>
        <ul id="detail-features" style="margin:0;padding-left:20px;line-height:1.8;">{feat_html}</ul>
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
        <div class="info-kv"><span class="info-k" data-i18n="compat_label">Java Versions</span><span class="info-v" data-i18n="{compat_key}">{ver_label}</span></div>
        <div class="info-kv"><span class="info-k" data-i18n="category_label">Category</span><span class="info-v">{item.get('cat', 'utility').capitalize()}</span></div>
        <div style="margin-top:16px;">
          <a href="{cf_url}" target="_blank" rel="noopener noreferrer" class="mc-btn" style="width:100%;" data-i18n="btn_download_cf">Download on CurseForge</a>
        </div>
      </section>
      <section class="panel">
        <h2 data-i18n="{install_h_key}">Quick Installation</h2>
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

    # Copy HyperFonts preview image if present
    hf_prev = WS_ROOT / "HyperFonts" / "preview.png"
    if hf_prev.exists():
        shutil.copy2(hf_prev, ROOT / "assets" / "hyperfonts_preview.png")

    (ROOT / "styles.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (ROOT / "data.js").write_text(build_data_js() + "\n", encoding="utf-8")
    (ROOT / "app.js").write_text(APP_JS.strip() + "\n", encoding="utf-8")
    (ROOT / "index.html").write_text(build_index_html(), encoding="utf-8")

    for p in PACKS:
        (ROOT / "packs" / f"{p['id'].lower()}.html").write_text(_build_product_page(p, "datapack"), encoding="utf-8")
    for t in TEXTURES:
        (ROOT / "textures" / f"{t['slug']}.html").write_text(_build_product_page(t, "texture"), encoding="utf-8")

    (WS_ROOT / "index.html").write_text(REDIRECT_HTML + "\n", encoding="utf-8")
    (WS_ROOT / "404.html").write_text(REDIRECT_HTML + "\n", encoding="utf-8")

    prev = ROOT / "assets" / "icons_preview.png"
    if prev.exists():
        prev.unlink()

    print(f"Generated site/index.html + {len(PACKS)} pack pages + {len(TEXTURES)} texture pages + root index.html & 404.html!")


if __name__ == "__main__":
    main()
