import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WS_ROOT = ROOT.parent

# ============================================================================
# 1. MULTILINGUAL TRANSLATIONS (FR / EN / ES / DE)
# ============================================================================

UI_I18N = {
    "fr": {
        "nav_home": "Accueil",
        "nav_packs": "Datapacks",
        "nav_textures": "Packs de textures",
        "hero_badge": "MINECRAFT JAVA EDITION • 1.16 À 26.2+",
        "hero_title": "AMÉLIOREZ VOTRE SURVIE MINECRAFT",
        "hero_sub": "17 datapacks modulaires, propres et optimisés pour la survie, le PvP et les serveurs multijoueurs — sans compromettre l'esprit vanilla.",
        "hero_cta": "Découvrir les Datapacks",
        "hero_bundle": "Télécharger ExtraHyperSurvival",
        "search_placeholder": "Rechercher un datapack...",
        "filter_all": "Tous",
        "filter_survival": "Survie",
        "filter_combat": "Combat",
        "filter_drops": "Drops & Loots",
        "filter_utility": "Utilitaire",
        "filter_world": "Monde & Crafts",
        "btn_details": "Voir la page",
        "btn_download": "Télécharger sur CurseForge",
        "textures_title": "Packs de Textures Hyper",
        "textures_sub": "Nos packs graphiques complémentaires pour Minecraft Java Edition.",
        "back_home": "← Retour aux Datapacks",
        "features_h": "Fonctionnalités principales",
        "commands_h": "Commandes en jeu",
        "compat_h": "Compatibilité",
        "compat_text": "Compatible avec Minecraft Java Edition 1.16 – 1.20.1 et 1.20.2 – 26.2+ (overlays automatiques inclus).",
        "install_h": "Installation rapide",
        "install_steps": [
            "Téléchargez le datapack sur CurseForge pour votre version de Minecraft.",
            "Ouvrez le dossier de votre monde (.minecraft/saves/VotreMonde/datapacks).",
            "Placez le fichier .zip dedans sans le décompresser.",
            "Lancez le monde ou exécutez /reload en jeu."
        ],
        "footer_note": "ExtraSurvival • Conçu pour Minecraft Java Edition. Non affilié à Mojang ou Microsoft.",
        "lang_label": "Langue",
    },
    "en": {
        "nav_home": "Home",
        "nav_packs": "Datapacks",
        "nav_textures": "Texture Packs",
        "hero_badge": "MINECRAFT JAVA EDITION • 1.16 TO 26.2+",
        "hero_title": "UPGRADE YOUR MINECRAFT SURVIVAL",
        "hero_sub": "17 modular, clean, and lightweight datapacks crafted for survival, PvP, and multiplayer servers while keeping the vanilla feel.",
        "hero_cta": "Browse Datapacks",
        "hero_bundle": "Download ExtraHyperSurvival",
        "search_placeholder": "Search a datapack...",
        "filter_all": "All",
        "filter_survival": "Survival",
        "filter_combat": "Combat",
        "filter_drops": "Drops & Loot",
        "filter_utility": "Utility",
        "filter_world": "World & Crafting",
        "btn_details": "View Details",
        "btn_download": "Download on CurseForge",
        "textures_title": "Hyper Texture Packs",
        "textures_sub": "Companion visual resource packs for Minecraft Java Edition.",
        "back_home": "← Back to Datapacks",
        "features_h": "Key Features",
        "commands_h": "In-Game Commands",
        "compat_h": "Compatibility",
        "compat_text": "Supports Minecraft Java Edition 1.16 – 1.20.1 and 1.20.2 – 26.2+ (automatic version overlays included).",
        "install_h": "Quick Installation",
        "install_steps": [
            "Download the datapack from CurseForge for your Minecraft version.",
            "Open your world folder (.minecraft/saves/YourWorld/datapacks).",
            "Drop the .zip archive inside without extracting it.",
            "Load the world or run /reload in-game."
        ],
        "footer_note": "ExtraSurvival • Built for Minecraft Java Edition. Not affiliated with Mojang or Microsoft.",
        "lang_label": "Language",
    },
    "es": {
        "nav_home": "Inicio",
        "nav_packs": "Datapacks",
        "nav_textures": "Packs de Texturas",
        "hero_badge": "MINECRAFT JAVA EDITION • 1.16 A 26.2+",
        "hero_title": "MEJORA TU SUPERVIVENCIA EN MINECRAFT",
        "hero_sub": "17 datapacks modulares, limpios y optimizados para supervivencia, PvP y servidores multijugador sin perder la esencia vanilla.",
        "hero_cta": "Explorar Datapacks",
        "hero_bundle": "Descargar ExtraHyperSurvival",
        "search_placeholder": "Buscar un datapack...",
        "filter_all": "Todos",
        "filter_survival": "Supervivencia",
        "filter_combat": "Combate",
        "filter_drops": "Drops y Botín",
        "filter_utility": "Utilidad",
        "filter_world": "Mundo y Crafteos",
        "btn_details": "Ver detalles",
        "btn_download": "Descargar en CurseForge",
        "textures_title": "Packs de Texturas Hyper",
        "textures_sub": "Packs visuales complementarios para Minecraft Java Edition.",
        "back_home": "← Volver a Datapacks",
        "features_h": "Características principales",
        "commands_h": "Comandos en el juego",
        "compat_h": "Compatibilidad",
        "compat_text": "Compatible con Minecraft Java Edition 1.16 – 1.20.1 y 1.20.2 – 26.2+ (overlays automáticos incluidos).",
        "install_h": "Instalación rápida",
        "install_steps": [
            "Descarga el datapack desde CurseForge para tu versión.",
            "Abre la carpeta de tu mundo (.minecraft/saves/TuMundo/datapacks).",
            "Coloca el archivo .zip dentro sin descomprimirlo.",
            "Entra al mundo o ejecuta /reload."
        ],
        "footer_note": "ExtraSurvival • Creado para Minecraft Java Edition. No afiliado a Mojang ni Microsoft.",
        "lang_label": "Idioma",
    },
    "de": {
        "nav_home": "Startseite",
        "nav_packs": "Datapacks",
        "nav_textures": "Texturpakete",
        "hero_badge": "MINECRAFT JAVA EDITION • 1.16 BIS 26.2+",
        "hero_title": "VERBESSERE DEIN MINECRAFT SURVIVAL",
        "hero_sub": "17 modulare, saubere und leichte Datapacks für Survival, PvP und Multiplayer-Server im Vanilla-Stil.",
        "hero_cta": "Datapacks entdecken",
        "hero_bundle": "ExtraHyperSurvival herunterladen",
        "search_placeholder": "Datapack suchen...",
        "filter_all": "Alle",
        "filter_survival": "Survival",
        "filter_combat": "Kampf",
        "filter_drops": "Drops & Beute",
        "filter_utility": "Werkzeuge",
        "filter_world": "Welt & Rezepte",
        "btn_details": "Details ansehen",
        "btn_download": "Auf CurseForge laden",
        "textures_title": "Hyper Texturpakete",
        "textures_sub": "Passende Ressourcenpakete für Minecraft Java Edition.",
        "back_home": "← Zurück zu den Datapacks",
        "features_h": "Hauptfunktionen",
        "commands_h": "Befehle im Spiel",
        "compat_h": "Kompatibilität",
        "compat_text": "Unterstützt Minecraft Java Edition 1.16 – 1.20.1 und 1.20.2 – 26.2+ (automatische Overlays inklusive).",
        "install_h": "Schnelle Installation",
        "install_steps": [
            "Lade das Datapack auf CurseForge für deine Version herunter.",
            "Öffne deinen Weltordner (.minecraft/saves/DeineWelt/datapacks).",
            "Lege die .zip-Datei unentpackt hinein.",
            "Starte die Welt oder führe /reload aus."
        ],
        "footer_note": "ExtraSurvival • Für Minecraft Java Edition. Nicht mit Mojang oder Microsoft verbunden.",
        "lang_label": "Sprache",
    },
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
        "features": {
            "fr": ["Inclut les 16 modules Extra* en un seul zip", "Aucune collision entre MobHeads et MobEggDrops", "Chaque module activable/désactivable indépendamment"],
            "en": ["Includes all 16 Extra* modules in one archive", "Zero conflict between MobHeads and MobEggDrops", "Each module can be toggled independently"],
            "es": ["Incluye los 16 módulos Extra* en un archivo", "Sin conflictos entre MobHeads y MobEggDrops", "Cada módulo se puede activar o desactivar por separado"],
            "de": ["Enthält alle 16 Extra*-Module in einer Datei", "Kein Konflikt zwischen MobHeads und MobEggDrops", "Jedes Modul einzeln umschaltbar"],
        },
        "cmds": ["/function extranophantoms:enable", "/function extraantimobgrief:settings", "/function extracraftrecipes:list"],
    },
    {
        "id": "ExtraNoPhantoms",
        "cat": "survival",
        "ns": "extranophantoms",
        "desc": {
            "fr": "Désactive le spawn naturel et manuel des fantômes avec avertissement dans le chat.",
            "en": "Disables natural and manual phantom spawning with an English chat warning on spawn egg use.",
            "es": "Desactiva la aparición natural y manual de fantasmas con aviso en el chat.",
            "de": "Deaktiviert natürliches und manuelles Spawnen von Phantomen mit Chat-Hinweis.",
        },
        "features": {
            "fr": ["Désactive doInsomnia / spawn_phantoms", "Bloque les œufs de spawn et /summon", "Message d'alerte lors d'un clic avec un œuf de fantôme"],
            "en": ["Disables doInsomnia / spawn_phantoms", "Blocks spawn eggs and /summon", "Chat warning when clicking a Phantom Spawn Egg"],
            "es": ["Desactiva doInsomnia / spawn_phantoms", "Bloquea huevos generadores y /summon", "Aviso en el chat al usar un huevo de fantasma"],
            "de": ["Deaktiviert doInsomnia / spawn_phantoms", "Blockiert Spawn-Eier und /summon", "Chat-Warnung bei Klick mit Phantom-Spawn-Ei"],
        },
        "cmds": ["/function extranophantoms:disable", "/function extranophantoms:enable", "/function extranophantoms:status"],
    },
    {
        "id": "ExtraAntiMobGrief",
        "cat": "survival",
        "ns": "extraantimobgrief",
        "desc": {
            "fr": "Empêche tous les mobs (Endermen, Creepers, Ghasts, Withers, Zombies) de détruire vos blocs, avec option fantômes dans /settings.",
            "en": "Prevents all mobs from griefing blocks, plus an optional Phantom toggle (OFF by default) in settings.",
            "es": "Evita que todos los mobs destruyan bloques, con opción de fantasmas en ajustes.",
            "de": "Verhindert Block-Griefing durch alle Mobs, inkl. optionaler Phantom-Einstellung.",
        },
        "features": {
            "fr": ["Bloque Endermen, Creepers, Ghasts, Withers et Zombies", "Menu interactif /function extraantimobgrief:settings", "Désactivation des fantômes incluse (désactivée de base)"],
            "en": ["Blocks Endermen, Creepers, Ghasts, Withers, and Zombies", "Interactive menu via /function extraantimobgrief:settings", "Optional Phantom blocker (disabled by default)"],
            "es": ["Bloquea Endermen, Creepers, Ghasts, Withers y Zombies", "Menú interactivo /function extraantimobgrief:settings", "Bloqueo opcional de fantasmas (desactivado por defecto)"],
            "de": ["Blockiert Endermen, Creeper, Ghasts, Wither und Zombies", "Interaktives Menü via /function extraantimobgrief:settings", "Optionaler Phantom-Schutz (standardmäßig aus)"],
        },
        "cmds": ["/function extraantimobgrief:settings", "/function extraantimobgrief:phantoms_on", "/function extraantimobgrief:phantoms_off"],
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
        "features": {
            "fr": ["10 % à 20 % de base selon la rareté (100 % Bosses)", "Bonus Butin jusqu'à 35 %", "100 % des loots vanilla conservés"],
            "en": ["10% to 20% base chance by rarity (100% Bosses)", "Looting bonus up to 35%", "Preserves 100% of vanilla drops"],
            "es": ["10 % a 20 % base según rareza (100 % Jefes)", "Bonus de Botín hasta 35 %", "Conserva el 100 % del botín vanilla"],
            "de": ["10 % bis 20 % Basischance (100 % Bosse)", "Plünderung-Bonus bis 35 %", "Alle Vanilla-Drops bleiben erhalten"],
        },
        "cmds": ["Automatic on player kill (see probability table below)"],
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
            "fr": "Permet d'obtenir le véritable œuf de spawn de n'importe quel mob du jeu avec un taux rare.",
            "en": "Grants a rare chance to drop the official spawn egg for every mob in Minecraft when killed by a player.",
            "es": "Añade una probabilidad rara de soltar el huevo generador oficial de cualquier mob.",
            "de": "Gibt eine seltene Chance auf das offizielle Spawn-Ei jedes Mobs bei Spielerkills.",
        },
        "features": {
            "fr": ["Couvre les 88 mobs ayant un œuf officiel", "12 % sur les animaux classiques (vache, poule, cochon, mouton)", "Boosté par l'enchantement Butin (Looting)"],
            "en": ["Covers all 88 mobs with official spawn eggs", "12% base chance on classic farm mobs (cow, chicken, pig, sheep)", "Boosted by Looting enchantment"],
            "es": ["Cubre los 88 mobs con huevo oficial", "12 % base en animales clásicos (vaca, pollo, cerdo, oveja)", "Aumenta con el encantamiento Botín"],
            "de": ["Deckt alle 88 Mobs mit offiziellem Spawn-Ei ab", "12 % Basis bei Nutztieren (Kuh, Huhn, Schwein, Schaf)", "Erhöht durch Plünderung"],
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
            "fr": "Fait tomber la tête du joueur vaincu avec son skin lors d'un combat PvP.",
            "en": "Drops the defeated player's head with their skin during PvP combat.",
            "es": "Suelta la cabeza del jugador derrotado con su skin en combate PvP.",
            "de": "Lässt den Kopf des besiegten Spielers mit seinem Skin im PvP fallen.",
        },
        "features": {
            "fr": ["Utilise minecraft:fill_player_head natif", "Fonctionne uniquement sur kill par joueur", "Activable/désactivable à chaud"],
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
            "fr": "Verrouille les joueurs morts pendant 30 minutes (configurable) en Spectateur sur leur bloc de mort avec Title compte à rebours.",
            "en": "Locks dead players in Spectator mode on their exact death block for 30 minutes (configurable) with a live countdown title.",
            "es": "Bloquea a los jugadores muertos en Espectador en su bloque de muerte durante 30 minutos con título de cuenta regresiva.",
            "de": "Sperrt gestorbene Spieler 30 Minuten lang (konfigurierbar) im Zuschauermodus am Todesblock mit Countdown-Titel.",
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
            "fr": "OmniTool Pierre, Fer, Diamant ou Netherite avec nom et lore colorés : s'adapte en Pioche, Hache, Pelle, Houe ou Épée en gardant durabilité et enchantements.",
            "en": "Colored OmniTool (Stone, Iron, Diamond, Netherite) that auto-switches between Pickaxe, Axe, Shovel, Hoe, and Sword while keeping durability and enchants.",
            "es": "OmniTool que cambia automáticamente entre Pico, Hacha, Pala, Azada y Espada conservando durabilidad y encantamientos.",
            "de": "OmniTool, das automatisch zwischen Spitzhacke, Axt, Schaufel, Hacke und Schwert wechselt und Haltbarkeit sowie Verzauberungen behält.",
        },
        "features": {
            "fr": ["Passe en Hache sur le bois, Pelle sur la terre, Épée sur les mobs", "Fallback automatique sur Pioche pour les autres blocs", "Conserve 100 % de la durabilité et des enchantements"],
            "en": ["Switches to Axe on wood, Shovel on dirt, Sword on mobs", "Pickaxe fallback on unknown blocks", "Preserves 100% durability and enchantments"],
            "es": ["Cambia a Hacha en madera, Pala en tierra y Espada en mobs", "Vuelve a Pico en bloques desconocidos", "Conserva durabilidad y encantamientos"],
            "de": ["Wechselt zu Axt auf Holz, Schaufel auf Erde, Schwert bei Mobs", "Spitzhacken-Fallback bei anderen Blöcken", "Behält Haltbarkeit und Verzauberungen"],
        },
        "cmds": ["/function extramultitool:give_stone", "/function extramultitool:give_iron", "/function extramultitool:give_diamond", "/function extramultitool:give_netherite"],
    },
    {
        "id": "ExtraEnderPocket",
        "cat": "utility",
        "ns": "extraenderpocket",
        "desc": {
            "fr": "Objet Ender Pocket non-posable (apparence Ender Chest) pour ouvrir un stockage portable partout, y compris dans le Nether et l'End.",
            "en": "Non-placeable Ender Pocket item (styled as an Ender Chest) to access portable storage anywhere, including the Nether and End.",
            "es": "Objeto Ender Pocket no colocable para abrir almacenamiento portátil en cualquier dimensión.",
            "de": "Nicht platzierbares Ender-Pocket-Item für mobilen Zugriff in Overworld, Nether und End.",
        },
        "features": {
            "fr": ["Impossible de le poser comme bloc par erreur", "Fonctionne dans l'Overworld, le Nether et l'End", "Utilise un coffre-minecart temporaire non-bloc en datapack"],
            "en": ["Cannot be placed as a block by accident", "Works across Overworld, Nether, and End", "Uses non-block temporary pocket entity in datapack"],
            "es": ["No se puede colocar como bloque por error", "Funciona en Overworld, Nether y End", "Almacenamiento portátil sin colocar bloques"],
            "de": ["Kann nicht versehentlich als Block platziert werden", "Funktioniert in Overworld, Nether und End", "Kein Block-Placement in der Welt"],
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
        "features": {
            "fr": ["Presets rapides : 16, 64 ou 99 (max vanilla 1.20.5+)", "Appliqué automatiquement dans l'inventaire", "Compatible Ender Pearls, Potions, Totems, Seaux, Panneaux..."],
            "en": ["Quick presets: 16, 64, or 99 (1.20.5+ vanilla cap)", "Automatically applied in hotbar & offhand", "Works on Ender Pearls, Potions, Totems, Buckets, Signs..."],
            "es": ["Modos rápidos: 16, 64 o 99 (límite vanilla)", "Se aplica automáticamente al inventario", "Funciona con perlas, pociones, tótems, cubos..."],
            "de": ["Presets: 16, 64 oder 99 (Vanilla-Limit)", "Automatisch im Inventar angewendet", "Für Enderperlen, Tränke, Totems, Eimer, Schilder..."],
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
        "features": {
            "fr": ["Conserve les données SpawnData du mob", "Fonctionne avec n'importe quelle pioche", "Compatible 1.16 à 26.2+"],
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
        "features": {
            "fr": ["Gère locatorBar (1.21.6–1.21.10) et locator_bar (1.21.11+)", "Idéal pour serveurs PvP / UHC / Survie secrète", "Réactivable à tout moment"],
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
        "features": {
            "fr": ["Limites absolues vanilla : min_y = -2032, max = +2031", "Portée de pose de blocs réglable (8, 12, 20 blocs)", "Sûr pour les nouveaux mondes 1.18 – 26.2+"],
            "en": ["Maximum vanilla dimension bounds: Y=-2032 to +2031", "Configurable block interaction reach (8, 12, 20 blocks)", "Built for 1.18 – 26.2+ worlds"],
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
            "fr": "Ajoute 23 recettes endgame complexes (Élytres, Trident, Totem, Spawner, Disques...) visibles directement dans le livre de recettes.",
            "en": "Adds 23 challenging endgame recipes (Elytra, Trident, Totem, Spawner, Music Discs...) unlocked directly in the Crafting Table recipe book.",
            "es": "Añade 23 recetas endgame difíciles (Elytra, Tridente, Tótem, Spawner, Discos...) visibles en la mesa de crafteo.",
            "de": "Fügt 23 anspruchsvolle Endgame-Rezepte (Elytra, Dreizack, Totem, Spawner, Schallplatten...) direkt im Rezeptbuch hinzu.",
        },
        "features": {
            "fr": ["Déblocage automatique dans le livre de recettes", "23 recettes exigeantes et équilibrées", "Commande /function extracraftrecipes:list incluse"],
            "en": ["Auto-unlocked in the Crafting Table Recipe Book", "23 balanced endgame recipes", "Includes /function extracraftrecipes:list command"],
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
    {"name": "HyperXray", "slug": "hyperxray", "desc": {"fr": "X-Ray propre avec contours de minerais, grottes wireframe, eau claire et compatibilité Sodium.", "en": "Clean X-Ray with outlined ores, cave wireframes, clear water, and Sodium compatibility.", "es": "X-Ray limpio con contornos de minerales, cuevas wireframe y compatibilidad con Sodium.", "de": "Sauberes X-Ray mit Erzkonturen, Höhlen-Wireframes und Sodium-Kompatibilität."}},
    {"name": "HyperFonts", "slug": "hyperfonts", "desc": {"fr": "8 polices lissées (MinecraftHD, PvP Cyberpunk, Roboto, Arial, Handwriting...) et symboles serveurs 4x HD.", "en": "8 smoothed custom fonts (MinecraftHD, Cyberpunk PvP, Roboto, Arial, Handwriting...) with 4x HD server symbols.", "es": "8 fuentes suavizadas y símbolos de servidor 4x HD.", "de": "8 geglättete Schriftarten und 4x HD Server-Symbole."}},
    {"name": "HyperBetterGrass", "slug": "hyperbettergrass", "desc": {"fr": "Style Fast Better Grass avec textures vanilla pour Overworld et Nether.", "en": "Fast Better Grass style using pure vanilla textures for Overworld and Nether.", "es": "Estilo Fast Better Grass usando texturas vanilla para Overworld y Nether.", "de": "Fast-Better-Grass-Stil mit reinen Vanilla-Texturen für Overworld und Nether."}},
]

CSS = """
:root {
  --bg: #171615;
  --surface: #21201e;
  --surface-2: #2b2926;
  --border: #3d3a36;
  --text: #f4f2ee;
  --muted: #b8b2a8;
  --mc-green: #3c8527;
  --mc-green-hi: #52a535;
  --mc-green-lo: #2a641c;
  --mc-gold: #ffaa00;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: "Segoe UI", "Noto Sans", system-ui, -apple-system, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.55;
}
a { color: inherit; text-decoration: none; }
.container { max-width: 1200px; margin: 0 auto; padding: 0 20px; }

/* Header */
.site-header {
  position: sticky; top: 0; z-index: 50;
  background: rgba(23, 22, 21, 0.96);
  border-bottom: 2px solid var(--border);
  backdrop-filter: blur(8px);
}
.header-inner {
  display: flex; align-items: center; justify-content: space-between;
  gap: 16px; min-height: 68px; flex-wrap: wrap;
}
.brand { display: flex; align-items: center; gap: 12px; font-weight: 800; font-size: 1.2rem; letter-spacing: 0.04em; }
.brand img { width: 38px; height: 38px; border-radius: 8px; }
.nav-links { display: flex; align-items: center; gap: 20px; font-weight: 600; color: var(--muted); }
.nav-links a:hover, .nav-links a:focus-visible { color: #fff; }
.lang-wrap { display: flex; align-items: center; gap: 8px; }
.lang-select {
  background: var(--surface-2); color: var(--text); border: 2px solid var(--border);
  border-radius: 6px; padding: 6px 10px; font-weight: 600; cursor: pointer;
}

/* Minecraft 3D Beveled Buttons */
.mc-btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 12px 22px; font-weight: 800; font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.04em;
  background: var(--mc-green); color: #fff;
  border-top: 3px solid var(--mc-green-hi);
  border-left: 3px solid var(--mc-green-hi);
  border-right: 3px solid var(--mc-green-lo);
  border-bottom: 4px solid var(--mc-green-lo);
  border-radius: 4px;
  cursor: pointer; transition: transform 0.12s ease, background 0.12s ease;
}
.mc-btn:hover { background: #46992e; transform: translateY(-1px); }
.mc-btn:active { transform: translateY(1px); }
.mc-btn-secondary {
  background: var(--surface-2);
  border-top: 3px solid #4d4a44;
  border-left: 3px solid #4d4a44;
  border-right: 3px solid #1a1917;
  border-bottom: 4px solid #1a1917;
}
.mc-btn-secondary:hover { background: #373430; }

/* Hero */
.hero {
  background: radial-gradient(circle at top right, rgba(60, 133, 39, 0.25), transparent 55%),
              linear-gradient(180deg, #1f221d 0%, var(--bg) 100%);
  border-bottom: 2px solid var(--border);
  padding: 64px 0 54px;
}
.hero-badge {
  display: inline-block; padding: 5px 12px; border-radius: 4px;
  background: rgba(82, 165, 53, 0.18); border: 1px solid var(--mc-green-hi);
  color: #9be87e; font-size: 0.78rem; font-weight: 800; letter-spacing: 0.08em;
}
.hero h1 { font-size: clamp(2rem, 4vw, 3.1rem); margin: 14px 0 12px; line-height: 1.1; font-weight: 900; }
.hero p { max-width: 700px; color: var(--muted); font-size: 1.1rem; margin: 0 0 26px; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 14px; }

/* Controls */
.section { padding: 48px 0; }
.controls-bar { display: flex; flex-wrap: wrap; gap: 14px; align-items: center; justify-content: space-between; margin-bottom: 26px; }
.search-input {
  background: var(--surface); color: var(--text); border: 2px solid var(--border);
  border-radius: 6px; padding: 11px 14px; min-width: 260px; font-size: 0.95rem;
}
.filter-pills { display: flex; flex-wrap: wrap; gap: 8px; }
.pill {
  background: var(--surface); color: var(--muted); border: 2px solid var(--border);
  border-radius: 4px; padding: 8px 14px; font-weight: 700; cursor: pointer;
}
.pill.active, .pill:hover { background: var(--mc-green); border-color: var(--mc-green-hi); color: #fff; }

/* Cards Grid */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(285px, 1fr)); gap: 20px; }
.card {
  background: var(--surface); border: 2px solid var(--border); border-radius: 8px;
  padding: 20px; display: flex; flex-direction: column; gap: 14px;
  transition: transform 0.14s ease, border-color 0.14s ease;
}
.card:hover { transform: translateY(-3px); border-color: var(--mc-green-hi); }
.card-head { display: flex; align-items: center; gap: 14px; }
.card-head img { width: 56px; height: 56px; border-radius: 12px; flex-shrink: 0; }
.card-head h2, .card-head h3 { margin: 0; font-size: 1.15rem; }
.ver-tag { display: inline-block; font-size: 0.75rem; color: #9be87e; font-weight: 700; margin-top: 2px; }
.card p { margin: 0; color: var(--muted); font-size: 0.94rem; flex: 1; }
.card-actions { display: flex; flex-direction: column; gap: 8px; }
.card-actions .mc-btn { width: 100%; padding: 10px 14px; font-size: 0.85rem; }

/* Detail Page */
.pack-hero { padding: 40px 0 28px; border-bottom: 2px solid var(--border); background: var(--surface); }
.pack-hero-inner { display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap; }
.pack-title-row { display: flex; align-items: center; gap: 20px; }
.pack-title-row img { width: 84px; height: 84px; border-radius: 16px; }
.pack-title-row h1 { margin: 0; font-size: clamp(1.7rem, 3vw, 2.5rem); }
.detail-grid { display: grid; grid-template-columns: 2fr 1fr; gap: 24px; margin-top: 28px; }
@media (max-width: 820px) { .detail-grid { grid-template-columns: 1fr; } }
.panel { background: var(--surface); border: 2px solid var(--border); border-radius: 8px; padding: 22px; margin-bottom: 20px; }
.panel h2 { margin-top: 0; font-size: 1.25rem; border-bottom: 1px solid var(--border); padding-bottom: 8px; }
.cmd-list { display: flex; flex-direction: column; gap: 8px; }
.cmd-code { background: #10100f; border: 1px solid var(--border); padding: 9px 12px; border-radius: 4px; font-family: Consolas, monospace; color: #9be87e; overflow-x: auto; }
.mc-table { width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 0.92rem; }
.mc-table th, .mc-table td { border: 1px solid var(--border); padding: 9px 12px; text-align: left; }
.mc-table th { background: var(--surface-2); }
.craft-overview-img { width: 100%; border-radius: 6px; border: 2px solid var(--border); margin-bottom: 16px; }
.craft-grid-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 12px; }
.craft-grid-cards img { width: 100%; border-radius: 4px; border: 1px solid var(--border); }

/* Footer */
.site-footer { border-top: 2px solid var(--border); padding: 28px 0; color: var(--muted); text-align: center; font-size: 0.9rem; margin-top: 40px; }
"""


def build_data_js() -> str:
    payload = {"ui": UI_I18N, "packs": PACKS, "textures": TEXTURES}
    return f"window.EXTRASURVIVAL_DATA = {json.dumps(payload, ensure_ascii=False)};"


APP_JS = """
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
"""


def render_header(prefix: str) -> str:
    return f"""
<header class="site-header">
  <div class="container header-inner">
    <a href="{prefix}index.html" class="brand">
      <img src="{prefix}assets/icons/ExtraHyperSurvival.png" alt="ExtraSurvival logo">
      <span>ExtraSurvival</span>
    </a>
    <nav class="nav-links" aria-label="Main navigation">
      <a href="{prefix}index.html" data-i18n="nav_home">Home</a>
      <a href="{prefix}index.html#datapacks" data-i18n="nav_packs">Datapacks</a>
      <a href="{prefix}index.html#textures" data-i18n="nav_textures">Texture Packs</a>
    </nav>
    <div class="lang-wrap">
      <label for="lang-select" data-i18n="lang_label" style="font-size:0.85rem;color:var(--muted);">Language</label>
      <select id="lang-select" class="lang-select" aria-label="Select language">
        <option value="fr">Français</option>
        <option value="en">English</option>
        <option value="es">Español</option>
        <option value="de">Deutsch</option>
      </select>
    </div>
  </div>
</header>"""


def render_footer() -> str:
    return """
<footer class="site-footer">
  <div class="container">
    <p data-i18n="footer_note">ExtraSurvival • Built for Minecraft Java Edition. Not affiliated with Mojang or Microsoft.</p>
  </div>
</footer>"""


def build_index_html() -> str:
    pack_cards = []
    for p in PACKS:
        slug = p["id"].lower()
        cf_url = f"https://www.curseforge.com/minecraft/data-packs/{p['id']}"
        pack_cards.append(f"""
        <article class="card pack-card" data-cat="{p['cat']}">
          <div class="card-head">
            <img src="./assets/icons/{p['id']}.png" alt="{p['id']} icon">
            <div>
              <h3>{p['id']}</h3>
              <span class="ver-tag">1.16 – 26.2+</span>
            </div>
          </div>
          <p data-pack-desc="{p['id']}">{html.escape(p['desc']['en'])}</p>
          <div class="card-actions">
            <a class="mc-btn mc-btn-secondary" href="./packs/{slug}.html" data-i18n="btn_details">View Details</a>
            <a class="mc-btn" href="{cf_url}" target="_blank" rel="noopener noreferrer" data-i18n="btn_download">Download on CurseForge</a>
          </div>
        </article>""")

    tex_cards = []
    for t in TEXTURES:
        cf_url = f"https://www.curseforge.com/minecraft/texture-packs/{t['slug']}"
        tex_cards.append(f"""
        <article class="card">
          <div class="card-head">
            <div>
              <h3>{t['name']}</h3>
              <span class="ver-tag">1.8 – 26.2+</span>
            </div>
          </div>
          <p data-tex-desc="{t['name']}">{html.escape(t['desc']['en'])}</p>
          <div class="card-actions">
            <a class="mc-btn" href="{cf_url}" target="_blank" rel="noopener noreferrer" data-i18n="btn_download">Download on CurseForge</a>
          </div>
        </article>""")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ExtraSurvival — Minecraft Datapacks &amp; Resource Packs</title>
  <link rel="icon" type="image/png" href="./assets/icons/ExtraHyperSurvival.png">
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
{render_header("./")}
<main>
  <section class="hero">
    <div class="container">
      <span class="hero-badge" data-i18n="hero_badge">MINECRAFT JAVA EDITION • 1.16 TO 26.2+</span>
      <h1 data-i18n="hero_title">UPGRADE YOUR MINECRAFT SURVIVAL</h1>
      <p data-i18n="hero_sub">17 modular, clean, and lightweight datapacks crafted for survival, PvP, and multiplayer servers while keeping the vanilla feel.</p>
      <div class="hero-actions">
        <a href="#datapacks" class="mc-btn" data-i18n="hero_cta">Browse Datapacks</a>
        <a href="https://www.curseforge.com/minecraft/data-packs/ExtraHyperSurvival" target="_blank" rel="noopener noreferrer" class="mc-btn mc-btn-secondary" data-i18n="hero_bundle">Download ExtraHyperSurvival</a>
      </div>
    </div>
  </section>

  <section id="datapacks" class="section container">
    <div class="controls-bar">
      <input id="pack-search" class="search-input" type="search" data-i18n-placeholder="search_placeholder" placeholder="Search a datapack..." aria-label="Search datapacks">
      <div class="filter-pills" role="group" aria-label="Category filters">
        <button class="pill active" data-filter="all" data-i18n="filter_all">All</button>
        <button class="pill" data-filter="survival" data-i18n="filter_survival">Survival</button>
        <button class="pill" data-filter="combat" data-i18n="filter_combat">Combat</button>
        <button class="pill" data-filter="drops" data-i18n="filter_drops">Drops &amp; Loot</button>
        <button class="pill" data-filter="utility" data-i18n="filter_utility">Utility</button>
        <button class="pill" data-filter="world" data-i18n="filter_world">World &amp; Crafting</button>
      </div>
    </div>
    <div class="grid">
      {''.join(pack_cards)}
    </div>
  </section>

  <section id="textures" class="section container">
    <h2 data-i18n="textures_title" style="font-size:1.8rem;margin-bottom:6px;">Hyper Texture Packs</h2>
    <p data-i18n="textures_sub" style="color:var(--muted);margin-bottom:24px;">Companion visual resource packs for Minecraft Java Edition.</p>
    <div class="grid">
      {''.join(tex_cards)}
    </div>
  </section>
</main>
{render_footer()}
<script src="./data.js"></script>
<script src="./app.js"></script>
</body>
</html>"""


def build_pack_page(p: dict) -> str:
    cf_url = f"https://www.curseforge.com/minecraft/data-packs/{p['id']}"
    cmds_html = "".join(f'<code class="cmd-code">{html.escape(c)}</code>' for c in p["cmds"])
    feats_html = "".join(f"<li>{html.escape(f)}</li>" for f in p["features"]["en"])
    extra_panel = ""
    if "table_html" in p:
        extra_panel += f'<section class="panel"><h2>Drop Probabilities</h2>{p["table_html"]}</section>'
    if "crafts_html" in p:
        extra_panel += f'<section class="panel"><h2>Crafting Recipes</h2>{p["crafts_html"]}</section>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{p['id']} — ExtraSurvival</title>
  <link rel="icon" type="image/png" href="../assets/icons/{p['id']}.png">
  <link rel="stylesheet" href="../styles.css">
</head>
<body>
{render_header("../")}
<main id="pack-detail-root" data-pack-id="{p['id']}">
  <section class="pack-hero">
    <div class="container pack-hero-inner">
      <div>
        <a href="../index.html" data-i18n="back_home" style="color:#9be87e;font-weight:700;display:inline-block;margin-bottom:14px;">← Back to Datapacks</a>
        <div class="pack-title-row">
          <img src="../assets/icons/{p['id']}.png" alt="{p['id']} icon">
          <div>
            <h1>{p['id']}</h1>
            <p id="detail-desc" style="color:var(--muted);margin:6px 0 0;max-width:650px;">{html.escape(p['desc']['en'])}</p>
          </div>
        </div>
      </div>
      <a class="mc-btn" href="{cf_url}" target="_blank" rel="noopener noreferrer" data-i18n="btn_download">Download on CurseForge</a>
    </div>
  </section>

  <section class="container detail-grid">
    <div>
      <article class="panel">
        <h2 data-i18n="features_h">Key Features</h2>
        <ul id="detail-features">{feats_html}</ul>
      </article>
      {extra_panel}
      <article class="panel">
        <h2 data-i18n="commands_h">In-Game Commands</h2>
        <div class="cmd-list">{cmds_html}</div>
      </article>
    </div>
    <aside>
      <article class="panel">
        <h2 data-i18n="compat_h">Compatibility</h2>
        <p data-i18n="compat_text">Supports Minecraft Java Edition 1.16 – 1.20.1 and 1.20.2 – 26.2+ (automatic version overlays included).</p>
      </article>
      <article class="panel">
        <h2 data-i18n="install_h">Quick Installation</h2>
        <ol id="detail-install" style="padding-left:20px;color:var(--muted);"></ol>
      </article>
    </aside>
  </section>
</main>
{render_footer()}
<script src="../data.js"></script>
<script src="../app.js"></script>
</body>
</html>"""


REDIRECT_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url=./site/index.html">
  <title>Redirecting to ExtraSurvival...</title>
  <script>
    (function() {
      var p = window.location.pathname;
      if (window.location.protocol === "file:") {
        window.location.replace("./site/index.html");
        return;
      }
      if (p.indexOf("/ExtraSurvival/") !== -1) {
        window.location.replace("/ExtraSurvival/site/index.html");
      } else {
        window.location.replace("/site/index.html");
      }
    })();
  </script>
</head>
<body style="background:#171615;color:#f4f2ee;font-family:sans-serif;padding:40px;text-align:center;">
  <p>Redirecting to <a href="./site/index.html" style="color:#52a535;">ExtraSurvival</a>...</p>
</body>
</html>"""


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / "packs").mkdir(parents=True, exist_ok=True)

    (ROOT / "styles.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (ROOT / "data.js").write_text(build_data_js() + "\n", encoding="utf-8")
    (ROOT / "app.js").write_text(APP_JS.strip() + "\n", encoding="utf-8")
    (ROOT / "index.html").write_text(build_index_html(), encoding="utf-8")

    for p in PACKS:
        (ROOT / "packs" / f"{p['id'].lower()}.html").write_text(build_pack_page(p), encoding="utf-8")

    # Root index.html and 404.html redirecting to /site/index.html
    (WS_ROOT / "index.html").write_text(REDIRECT_HTML + "\n", encoding="utf-8")
    (WS_ROOT / "404.html").write_text(REDIRECT_HTML + "\n", encoding="utf-8")

    prev = ROOT / "assets" / "icons_preview.png"
    if prev.exists():
        prev.unlink()

    print(f"Generated site/index.html + {len(PACKS)} pack pages + root index.html & 404.html!")


if __name__ == "__main__":
    main()
