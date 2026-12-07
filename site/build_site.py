import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WS_ROOT = ROOT.parent

# ============================================================================
# 1. 6-LANGUAGE TRANSLATIONS (FR / EN / ES / DE / PT / IT)
# ============================================================================

VERSION_STOPS = ["1.8", "1.12", "1.16", "1.17", "1.18", "1.19", "1.20.2", "1.20.5", "1.21.2", "1.21.6", "26.2+"]

UI_I18N = {
    "fr": {
        "nav_search": "Rechercher...",
        "nav_home": "Accueil",
        "nav_bug": "Signaler un bug",
        "nav_legal": "CGU & Mentions légales",
        "btn_back": "Retour",
        "btn_choose_font": "Choisir la police",
        "hf_modal_title": "Choisissez votre police HyperFonts",
        "hf_modal_sub": "Prévisualisez chaque police lissée et téléchargez directement le pack .zip :",
        "carousel_title": "À découvrir",
        "carousel_sub": "Explorez une sélection aléatoire de datapacks, packs de textures et plugins ExtraSurvival.",
        "bug_title": "Signaler un bug",
        "bug_sub": "Décrivez le problème rencontré : votre demande sera pré-remplie sur GitHub Issues.",
        "bug_type": "Type de contenu",
        "bug_item": "Pack / Extension concerné(e)",
        "bug_ver": "Version Minecraft",
        "bug_env": "Environnement / Serveur",
        "bug_summary": "Titre court du bug",
        "bug_desc": "Description détaillée & étapes pour reproduire",
        "bug_severity": "Impact / Gravité",
        "bug_addons": "Autres packs / plugins / mods installés (optionnel)",
        "bug_logs": "Message d'erreur ou logs console (optionnel)",
        "bug_submit": "Envoyer sur GitHub",
        "btn_report_pack": "Signaler un bug pour ce pack",
        "plugins_title": "Plugins Bukkit / Paper / Folia",
        "plugins_sub": "Plugins ultra-optimisés pour serveurs Spigot, Paper, Purpur, Folia et Leaf (1.8 – 26.2+).",
        "plugin_install_h": "Installation (Plugin)",
        "plugin_install_steps": [
            "Téléchargez le fichier .jar depuis CurseForge.",
            "Placez le .jar dans le dossier /plugins/ de votre serveur.",
            "Redémarrez le serveur (Spigot, Paper, Purpur, Folia ou Leaf).",
            "Configurez config.yml et utilisez la commande de rechargement."
        ],
        "nav_datapacks": "Datapacks",
        "nav_textures": "Packs de textures",
        "nav_plugins": "Plugins",
        "nav_mods": "Mods",
        "nav_addons": "Addons",
        "hero_title": "AMÉLIOREZ VOTRE SURVIE MINECRAFT",
        "hero_sub": "Des datapacks modulaires, packs de textures et extensions légers pour enrichir votre survie Minecraft.",
        "hero_cta": "Explorer les Datapacks",
        "hero_textures": "Packs de textures",
        "hero_all": "Tout explorer",
        "search_placeholder": "Rechercher un pack, un bloc, une fonctionnalité...",
        "filter_btn": "Filtres",
        "filter_type_label": "Type",
        "filter_ed_label": "Édition",
        "filter_ver_label": "Plage de versions",
        "filter_cat_label": "Catégorie",
        "ed_all": "Toutes",
        "ed_java": "Java Edition",
        "ed_bedrock": "Bedrock Edition",
        "type_all": "Tous",
        "type_datapack": "Datapacks",
        "type_texture": "Packs de textures",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "type_addon": "Addons",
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
        "dp_title": "Datapacks Minecraft",
        "dp_sub": "Modules survie propres et configurables, avec prise en charge automatique de la 1.16 à la 26.2+.",
        "textures_title": "Packs de Textures Hyper",
        "textures_sub": "Packs graphiques optimisés haute visibilité et typographies HD.",
        "search_title": "Recherche & Filtres",
        "search_sub": "Filtrez par type, édition (Java / Bedrock), plage de versions et catégorie.",
        "results_count": "résultats",
        "back_home": "← Retour à l'accueil",
        "overview_h": "Documentation & README",
        "features_h": "Points clés",
        "commands_h": "Commandes & Paramètres",
        "info_h": "Informations",
        "compat_label": "Versions",
        "compat_text": "Java 1.16 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+",
        "category_label": "Catégorie",
        "platform_label": "Format",
        "install_h": "Installation (Datapack)",
        "install_steps": [
            "Téléchargez l'archive .zip correspondant à votre version Minecraft.",
            "Ouvrez .minecraft/saves/VotreMonde/datapacks.",
            "Glissez-y le .zip sans le décompresser.",
            "Lancez votre monde ou exécutez /reload en jeu."
        ],
        "tex_install_h": "Installation (Pack de textures)",
        "tex_install_steps": [
            "Téléchargez le .zip sur CurseForge, Modrinth ou GitHub.",
            "Ouvrez Options → Packs de ressources → Ouvrir le dossier.",
            "Déplacez le .zip dans resourcepacks.",
            "Activez le pack dans la colonne de droite et validez."
        ],
        "author_bio": "Créateur de jeux, datapacks et packs de textures Minecraft.",
        "footer_note": "MCTool • Créé par Pinou007 pour Minecraft. Non affilié à Mojang ou Microsoft.",
        "theme_sys_title": "Thème : Système (cliquer pour changer)",
        "theme_dark_title": "Thème : Sombre (cliquer pour changer)",
        "theme_light_title": "Thème : Clair (cliquer pour changer)",
        "no_results": "Aucun contenu trouvé pour ces filtres.",
        "md_features": "Fonctionnalités principales",
        "md_commands": "Commandes en jeu",
        "md_compat": "Compatibilité & Archives",
        "md_install": "Installation rapide",
    },
    "en": {
        "nav_search": "Search...",
        "nav_home": "Home",
        "nav_bug": "Report a Bug",
        "nav_legal": "Terms & Legal",
        "btn_back": "Back",
        "btn_choose_font": "Choose Font",
        "hf_modal_title": "Choose Your HyperFonts Style",
        "hf_modal_sub": "Preview each smoothed font live and download its .zip pack directly:",
        "carousel_title": "Discover & Featured",
        "carousel_sub": "Explore a randomized showcase of ExtraSurvival datapacks, resource packs & plugins.",
        "bug_title": "Report a Bug",
        "bug_sub": "Fill out the details below and submit directly to GitHub Issues.",
        "bug_type": "Content Type",
        "bug_item": "Affected Pack / Addon",
        "bug_ver": "Minecraft Version",
        "bug_env": "Environment / Loader",
        "bug_summary": "Short Bug Title",
        "bug_desc": "Detailed Description & Steps to Reproduce",
        "bug_severity": "Severity / Impact",
        "bug_addons": "Other packs / plugins / mods installed (optional)",
        "bug_logs": "Error message or console logs (optional)",
        "bug_submit": "Submit on GitHub",
        "btn_report_pack": "Report a bug for this pack",
        "plugins_title": "Bukkit / Paper / Folia Plugins",
        "plugins_sub": "Ultra-optimized server plugins for Spigot, Paper, Purpur, Folia & Leaf (1.8 – 26.2+).",
        "plugin_install_h": "Installation (Plugin)",
        "plugin_install_steps": [
            "Download the .jar file from CurseForge.",
            "Drop the .jar into your server's /plugins/ folder.",
            "Restart your server (Spigot, Paper, Purpur, Folia, or Leaf).",
            "Edit config.yml and run the plugin reload command."
        ],
        "nav_datapacks": "Datapacks",
        "nav_textures": "Texture Packs",
        "nav_plugins": "Plugins",
        "nav_mods": "Mods",
        "nav_addons": "Addons",
        "hero_title": "UPGRADE YOUR MINECRAFT SURVIVAL",
        "hero_sub": "Modular datapacks, crisp resource packs, and lightweight utilities crafted for solo and multiplayer survival.",
        "hero_cta": "Browse Datapacks",
        "hero_textures": "Texture Packs",
        "hero_all": "Explore All",
        "search_placeholder": "Search a pack, block, feature, or keyword...",
        "filter_btn": "Filters",
        "filter_type_label": "Type",
        "filter_ed_label": "Edition",
        "filter_ver_label": "Version Range",
        "filter_cat_label": "Category",
        "ed_all": "All",
        "ed_java": "Java Edition",
        "ed_bedrock": "Bedrock Edition",
        "type_all": "All",
        "type_datapack": "Datapacks",
        "type_texture": "Texture Packs",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "type_addon": "Addons",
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
        "dp_title": "Minecraft Datapacks",
        "dp_sub": "Clean, configurable survival packs with automatic overlays supporting 1.16 to 26.2+.",
        "textures_title": "Hyper Texture Packs",
        "textures_sub": "High-visibility resource packs and crisp HD custom fonts.",
        "search_title": "Search & Filters",
        "search_sub": "Filter by format, edition (Java / Bedrock), version range, and category.",
        "results_count": "results",
        "back_home": "← Back to home",
        "overview_h": "Documentation & README",
        "features_h": "Highlights",
        "commands_h": "Commands & Settings",
        "info_h": "Package Info",
        "compat_label": "Versions",
        "compat_text": "Java 1.16 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+",
        "category_label": "Category",
        "platform_label": "Format",
        "install_h": "Installation (Datapack)",
        "install_steps": [
            "Download the .zip archive matching your Minecraft version.",
            "Open .minecraft/saves/YourWorld/datapacks.",
            "Drop the .zip archive inside without extracting.",
            "Join your world or run /reload in-game."
        ],
        "tex_install_h": "Installation (Resource Pack)",
        "tex_install_steps": [
            "Download the .zip from CurseForge, Modrinth, or GitHub.",
            "Go to Options → Resource Packs → Open Pack Folder.",
            "Place the .zip archive inside resourcepacks.",
            "Enable the pack in Selected and click Done."
        ],
        "author_bio": "Creator of Minecraft datapacks, resource packs, and custom survival tools.",
        "footer_note": "MCTool • Created by Pinou007 for Minecraft. Not affiliated with Mojang or Microsoft.",
        "theme_sys_title": "Theme: System (click to cycle)",
        "theme_dark_title": "Theme: Dark (click to cycle)",
        "theme_light_title": "Theme: Light (click to cycle)",
        "no_results": "No content found matching these filters.",
        "md_features": "Key Features",
        "md_commands": "In-Game Commands",
        "md_compat": "Compatibility & Archives",
        "md_install": "Quick Installation",
    },
    "es": {
        "nav_search": "Buscar...",
        "nav_bug": "Reportar bug",
        "carousel_title": "Selección aleatoria",
        "bug_title": "Reportar un bug",
        "bug_sub": "Completa los datos para abrir la incidencia directamente en GitHub.",
        "bug_type": "Tipo",
        "bug_item": "Pack afectado",
        "bug_ver": "Versión de Minecraft",
        "bug_env": "Entorno / Servidor",
        "bug_summary": "Título breve",
        "bug_desc": "Descripción detallada",
        "bug_submit": "Enviar a GitHub",
        "nav_datapacks": "Datapacks",
        "nav_textures": "Packs de Texturas",
        "nav_plugins": "Plugins",
        "nav_mods": "Mods",
        "nav_addons": "Addons",
        "hero_title": "MEJORA TU SUPERVIVENCIA MINECRAFT",
        "hero_sub": "Datapacks modulares, packs de texturas nítidos y utilidades ligeras para supervivencia y servidores.",
        "hero_cta": "Explorar Datapacks",
        "hero_textures": "Packs de Texturas",
        "hero_all": "Ver Todo",
        "search_placeholder": "Buscar pack, bloque o función...",
        "filter_btn": "Filtros",
        "filter_type_label": "Tipo",
        "filter_ed_label": "Edición",
        "filter_ver_label": "Rango de versiones",
        "filter_cat_label": "Categoría",
        "ed_all": "Todas",
        "ed_java": "Java Edition",
        "ed_bedrock": "Bedrock Edition",
        "type_all": "Todos",
        "type_datapack": "Datapacks",
        "type_texture": "Packs de Texturas",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "type_addon": "Addons",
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
        "dp_title": "Datapacks Minecraft",
        "dp_sub": "Módulos de supervivencia limpios y configurables de 1.16 a 26.2+.",
        "textures_title": "Packs de Texturas Hyper",
        "textures_sub": "Packs visuales de alta visibilidad y tipografías HD.",
        "search_title": "Búsqueda y Filtros",
        "search_sub": "Filtra por tipo, edición (Java / Bedrock), rango de versiones y categoría.",
        "results_count": "resultados",
        "back_home": "← Volver al inicio",
        "overview_h": "Documentación y README",
        "features_h": "Puntos clave",
        "commands_h": "Comandos y Ajustes",
        "info_h": "Información",
        "compat_label": "Versiones",
        "compat_text": "Java 1.16 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+",
        "category_label": "Categoría",
        "platform_label": "Formato",
        "install_h": "Instalación (Datapack)",
        "install_steps": [
            "Descarga el archivo .zip de tu versión de Minecraft.",
            "Abre .minecraft/saves/TuMundo/datapacks.",
            "Coloca el .zip sin descomprimir.",
            "Entra al mundo o ejecuta /reload."
        ],
        "tex_install_h": "Instalación (Texturas)",
        "tex_install_steps": [
            "Descarga el .zip desde CurseForge, Modrinth o GitHub.",
            "Ve a Opciones → Paquetes de recursos → Abrir carpeta.",
            "Mueve el .zip a resourcepacks.",
            "Actívalo y pulsa Aceptar."
        ],
        "author_bio": "Creador de datapacks, packs de texturas y herramientas para Minecraft.",
        "footer_note": "ExtraSurvival • Creado por Pinou007 para Minecraft. No afiliado a Mojang ni Microsoft.",
        "theme_sys_title": "Tema: Sistema (clic para cambiar)",
        "theme_dark_title": "Tema: Oscuro (clic para cambiar)",
        "theme_light_title": "Tema: Claro (clic para cambiar)",
        "no_results": "No se encontraron resultados con estos filtros.",
        "md_features": "Características principales",
        "md_commands": "Comandos en el juego",
        "md_compat": "Compatibilidad y Archivos",
        "md_install": "Instalación rápida",
    },
    "de": {
        "nav_search": "Suchen...",
        "nav_bug": "Bug melden",
        "carousel_title": "Zufällige Auswahl",
        "bug_title": "Bug melden",
        "bug_sub": "Fülle das Formular aus, um direkt ein GitHub-Issue zu erstellen.",
        "bug_type": "Typ",
        "bug_item": "Betroffenes Paket",
        "bug_ver": "Minecraft-Version",
        "bug_env": "Umgebung / Server",
        "bug_summary": "Kurztitel",
        "bug_desc": "Beschreibung & Schritte",
        "bug_submit": "Auf GitHub senden",
        "nav_datapacks": "Datapacks",
        "nav_textures": "Texturpakete",
        "nav_plugins": "Plugins",
        "nav_mods": "Mods",
        "nav_addons": "Addons",
        "hero_title": "VERBESSERE DEIN MINECRAFT SURVIVAL",
        "hero_sub": "Modulare Datapacks, scharfe Texturpakete und schlanke Werkzeuge für Survival und Multiplayer.",
        "hero_cta": "Datapacks ansehen",
        "hero_textures": "Texturpakete",
        "hero_all": "Alles entdecken",
        "search_placeholder": "Pack, Block oder Funktion suchen...",
        "filter_btn": "Filter",
        "filter_type_label": "Typ",
        "filter_ed_label": "Edition",
        "filter_ver_label": "Versionsbereich",
        "filter_cat_label": "Kategorie",
        "ed_all": "Alle",
        "ed_java": "Java Edition",
        "ed_bedrock": "Bedrock Edition",
        "type_all": "Alle",
        "type_datapack": "Datapacks",
        "type_texture": "Texturpakete",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "type_addon": "Addons",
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
        "dp_title": "Minecraft Datapacks",
        "dp_sub": "Saubere, konfigurierbare Survival-Pakete für 1.16 bis 26.2+.",
        "textures_title": "Hyper Texturpakete",
        "textures_sub": "Hochkontrast-Ressourcenpakete und geglättete HD-Schriftarten.",
        "search_title": "Suche & Filter",
        "search_sub": "Nach Typ, Edition (Java / Bedrock), Versionsbereich und Kategorie filtern.",
        "results_count": "Ergebnisse",
        "back_home": "← Zurück zur Startseite",
        "overview_h": "Dokumentation & README",
        "features_h": "Highlights",
        "commands_h": "Befehle & Einstellungen",
        "info_h": "Paket-Info",
        "compat_label": "Versionen",
        "compat_text": "Java 1.16 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+",
        "category_label": "Kategorie",
        "platform_label": "Format",
        "install_h": "Installation (Datapack)",
        "install_steps": [
            "Lade die passende .zip-Datei herunter.",
            "Öffne .minecraft/saves/DeineWelt/datapacks.",
            "Lege die .zip-Datei unentpackt hinein.",
            "Starte die Welt oder führe /reload aus."
        ],
        "tex_install_h": "Installation (Texturpaket)",
        "tex_install_steps": [
            "Lade die .zip-Datei über CurseForge, Modrinth oder GitHub.",
            "Gehe zu Optionen → Ressourcenpakete → Ordner öffnen.",
            "Verschiebe die .zip-Datei nach resourcepacks.",
            "Aktiviere das Paket und klicke auf Fertig."
        ],
        "author_bio": "Entwickler von Minecraft-Datapacks, Ressourcenpaketen und Survival-Tools.",
        "footer_note": "ExtraSurvival • Erstellt von Pinou007 für Minecraft. Nicht mit Mojang oder Microsoft verbunden.",
        "theme_sys_title": "Design: System (klicken zum Wechseln)",
        "theme_dark_title": "Design: Dunkel (klicken zum Wechseln)",
        "theme_light_title": "Design: Hell (klicken zum Wechseln)",
        "no_results": "Keine passenden Inhalte gefunden.",
        "md_features": "Hauptfunktionen",
        "md_commands": "Befehle im Spiel",
        "md_compat": "Kompatibilität & Archive",
        "md_install": "Schnelle Installation",
    },
    "pt": {
        "nav_search": "Pesquisar...",
        "nav_bug": "Reportar bug",
        "carousel_title": "Destaque aleatório",
        "bug_title": "Reportar um bug",
        "bug_sub": "Preencha os detalhes para abrir o pedido diretamente no GitHub.",
        "bug_type": "Tipo",
        "bug_item": "Pacote afetado",
        "bug_ver": "Versão do Minecraft",
        "bug_env": "Ambiente / Servidor",
        "bug_summary": "Título curto",
        "bug_desc": "Descrição detalhada",
        "bug_submit": "Enviar no GitHub",
        "nav_datapacks": "Datapacks",
        "nav_textures": "Texturas",
        "nav_plugins": "Plugins",
        "nav_mods": "Mods",
        "nav_addons": "Addons",
        "hero_title": "MELHORE SEU MINECRAFT SURVIVAL",
        "hero_sub": "Datapacks modulares, pacotes de texturas leves e utilidades otimizadas para sobrevivência e servidores.",
        "hero_cta": "Explorar Datapacks",
        "hero_textures": "Texturas",
        "hero_all": "Ver Tudo",
        "search_placeholder": "Pesquisar pacote, bloco ou função...",
        "filter_btn": "Filtros",
        "filter_type_label": "Tipo",
        "filter_ed_label": "Edição",
        "filter_ver_label": "Faixa de versões",
        "filter_cat_label": "Categoria",
        "ed_all": "Todas",
        "ed_java": "Java Edition",
        "ed_bedrock": "Bedrock Edition",
        "type_all": "Todos",
        "type_datapack": "Datapacks",
        "type_texture": "Texturas",
        "type_plugin": "Plugins",
        "type_mod": "Mods",
        "type_addon": "Addons",
        "filter_all": "Todas",
        "filter_survival": "Sobrevivência",
        "filter_combat": "Combate",
        "filter_drops": "Drops & Saques",
        "filter_utility": "Utilidades",
        "filter_world": "Mundo & Crafts",
        "btn_card_download": "Baixar",
        "btn_coming_soon": "Em breve",
        "btn_download_cf": "Baixar no CurseForge",
        "opt_curseforge": "Baixar no CurseForge",
        "opt_modrinth": "Baixar no Modrinth",
        "opt_github": "Baixar no GitHub",
        "dp_title": "Datapacks Minecraft",
        "dp_sub": "Pacotes modulares configuráveis compatíveis da 1.16 à 26.2+.",
        "textures_title": "Pacotes de Texturas Hyper",
        "textures_sub": "Pacotes visuais de alta visibilidade e fontes HD.",
        "search_title": "Pesquisa & Filtros",
        "search_sub": "Filtre por tipo, edição (Java / Bedrock), faixa de versões e categoria.",
        "results_count": "resultados",
        "back_home": "← Voltar ao início",
        "overview_h": "Documentação & README",
        "features_h": "Destaques",
        "commands_h": "Comandos & Ajustes",
        "info_h": "Informações",
        "compat_label": "Versões",
        "compat_text": "Java 1.16 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+",
        "category_label": "Categoria",
        "platform_label": "Formato",
        "install_h": "Instalação (Datapack)",
        "install_steps": [
            "Baixe o arquivo .zip compatível com sua versão.",
            "Abra .minecraft/saves/SeuMundo/datapacks.",
            "Coloque o .zip dentro sem extrair.",
            "Entre no mundo ou execute /reload."
        ],
        "tex_install_h": "Instalação (Textura)",
        "tex_install_steps": [
            "Baixe o .zip no CurseForge, Modrinth ou GitHub.",
            "Vá em Opções → Pacotes de Recursos → Abrir Pasta.",
            "Coloque o .zip dentro de resourcepacks.",
            "Ative o pacote e clique em Concluído."
        ],
        "author_bio": "Criador de datapacks, pacotes de texturas e ferramentas para Minecraft.",
        "footer_note": "ExtraSurvival • Criado por Pinou007 para Minecraft. Não afiliado à Mojang ou Microsoft.",
        "theme_sys_title": "Tema: Sistema (clique para alterar)",
        "theme_dark_title": "Tema: Escuro (clique para alterar)",
        "theme_light_title": "Tema: Claro (clique para alterar)",
        "no_results": "Nenhum conteúdo encontrado com estes filtros.",
        "md_features": "Recursos Principais",
        "md_commands": "Comandos no Jogo",
        "md_compat": "Compatibilidade & Arquivos",
        "md_install": "Instalação Rápida",
    },
    "it": {
        "nav_search": "Cerca...",
        "nav_bug": "Segnala bug",
        "carousel_title": "In evidenza casuale",
        "bug_title": "Segnala un bug",
        "bug_sub": "Compila i campi per inviare la segnalazione su GitHub Issues.",
        "bug_type": "Tipo",
        "bug_item": "Pacchetto interessato",
        "bug_ver": "Versione Minecraft",
        "bug_env": "Ambiente / Server",
        "bug_summary": "Titolo breve",
        "bug_desc": "Descrizione dettagliata",
        "bug_submit": "Invia su GitHub",
        "nav_datapacks": "Datapack",
        "nav_textures": "Texture Pack",
        "nav_plugins": "Plugin",
        "nav_mods": "Mod",
        "nav_addons": "Addon",
        "hero_title": "POTENZIA LA TUA SURVIVAL MINECRAFT",
        "hero_sub": "Datapack modulari, texture pack nitidi e utility leggere per sopravvivenza e server multiplayer.",
        "hero_cta": "Esplora i Datapack",
        "hero_textures": "Texture Pack",
        "hero_all": "Esplora Tutto",
        "search_placeholder": "Cerca un pack, oggetto o funzione...",
        "filter_btn": "Filtri",
        "filter_type_label": "Tipo",
        "filter_ed_label": "Edizione",
        "filter_ver_label": "Intervallo versioni",
        "filter_cat_label": "Categoria",
        "ed_all": "Tutte",
        "ed_java": "Java Edition",
        "ed_bedrock": "Bedrock Edition",
        "type_all": "Tutti",
        "type_datapack": "Datapack",
        "type_texture": "Texture Pack",
        "type_plugin": "Plugin",
        "type_mod": "Mod",
        "type_addon": "Addon",
        "filter_all": "Tutte",
        "filter_survival": "Sopravvivenza",
        "filter_combat": "Combattimento",
        "filter_drops": "Drop & Bottino",
        "filter_utility": "Utilità",
        "filter_world": "Mondo & Crafting",
        "btn_card_download": "Scarica",
        "btn_coming_soon": "In arrivo",
        "btn_download_cf": "Scarica su CurseForge",
        "opt_curseforge": "Scarica su CurseForge",
        "opt_modrinth": "Scarica su Modrinth",
        "opt_github": "Scarica su GitHub",
        "dp_title": "Datapack Minecraft",
        "dp_sub": "Moduli survival configurabili compatibili dalla 1.16 alla 26.2+.",
        "textures_title": "Hyper Texture Pack",
        "textures_sub": "Pacchetti grafici ad alta visibilità e font HD personalizzati.",
        "search_title": "Ricerca e Filtri",
        "search_sub": "Filtra per tipo, edizione (Java / Bedrock), versioni e categoria.",
        "results_count": "risultati",
        "back_home": "← Torna alla home",
        "overview_h": "Documentazione & README",
        "features_h": "Caratteristiche",
        "commands_h": "Comandi e Impostazioni",
        "info_h": "Informazioni",
        "compat_label": "Versioni",
        "compat_text": "Java 1.16 – 26.2+",
        "compat_tex_text": "Java 1.8 – 26.2+",
        "category_label": "Categoria",
        "platform_label": "Formato",
        "install_h": "Installazione (Datapack)",
        "install_steps": [
            "Scarica l'archivio .zip adatto alla tua versione.",
            "Apri .minecraft/saves/TuoMondo/datapacks.",
            "Copia il file .zip senza estrarlo.",
            "Carica il mondo o esegui /reload."
        ],
        "tex_install_h": "Installazione (Texture Pack)",
        "tex_install_steps": [
            "Scarica lo .zip da CurseForge, Modrinth o GitHub.",
            "Vai su Opzioni → Pacchetti di risorse → Apri cartella.",
            "Inserisci lo .zip in resourcepacks.",
            "Attiva il pacchetto e clicca Fatto."
        ],
        "author_bio": "Creatore di datapack, texture pack e strumenti per Minecraft.",
        "footer_note": "ExtraSurvival • Creato da Pinou007 per Minecraft. Non affiliato a Mojang o Microsoft.",
        "theme_sys_title": "Tema: Sistema (clicca per cambiare)",
        "theme_dark_title": "Tema: Scuro (clicca per cambiare)",
        "theme_light_title": "Tema: Chiaro (clicca per cambiare)",
        "no_results": "Nessun risultato trovato per questi filtri.",
        "md_features": "Funzionalità principali",
        "md_commands": "Comandi in gioco",
        "md_compat": "Compatibilità e Archivi",
        "md_install": "Installazione rapida",
    },
}

LANGS = ("fr", "en", "es", "de", "pt", "it")

SVGS = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>',
    "all": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><rect x="1.5" y="1.5" width="5.5" height="5.5" rx="1"/><rect x="9" y="1.5" width="5.5" height="5.5" rx="1"/><rect x="1.5" y="9" width="5.5" height="5.5" rx="1"/><rect x="9" y="9" width="5.5" height="5.5" rx="1"/></svg>',
    "survival": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 1.5L2.5 3.8v4.1c0 3.3 2.3 5.9 5.5 6.6 3.2-.7 5.5-3.3 5.5-6.6V3.8L8 1.5z"/></svg>',
    "combat": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 13L13 3M13 13L3 3M4 10l2 2M12 10l-2 2"/></svg>',
    "drops": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="4" width="12" height="9.5" rx="1.2"/><path d="M2 8h12M6.8 7v2.5h2.4V7"/></svg>',
    "utility": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M3 13l7-7M8.5 3.5c2 0 4 1.5 4.5 4M6 4l4 4"/></svg>',
    "world": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><polygon points="8,1.5 14,4.8 14,11.2 8,14.5 2,11.2 2,4.8"/><path d="M8 8v6.5M8 8l6-3.2M8 8L2 4.8"/></svg>',
    "filter": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M2 3h12l-4.5 5.2v4.3l-3-1.5V8.2L2 3z"/></svg>',
    "datapack": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3 3h10v10H3z"/><path d="M6 6h4v4H6z"/></svg>',
    "texture": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="1.5"/><circle cx="6" cy="6" r="1.2"/><path d="M2.5 12l3.5-3.5 2.5 2 3-3.5 2 2.5"/></svg>',
    "addon": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M2 3h12v3H2zm1 4h10v6H3zm2 1.5v3h6v-3z"/></svg>',
    "plugin": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M6 2v3M10 2v3M4 5h8v3a4 4 0 01-8 0V5zM8 12v2.5"/></svg>',
    "mod": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v2M8 12.5v2M1.5 8h2M12.5 8h2"/></svg>',
    "curseforge": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.326 9.215s4.9-.773 5.674-3.027h-7.507V4.4H0l2.032 2.358v2.415s5.127-.266 7.11 1.237c2.714 2.516-3.053 5.917-3.053 5.917l-.99 3.273c1.547-1.473 4.494-3.377 9.899-3.286-2.057.65-4.125 1.665-5.735 3.286h10.925l-1.029-3.273s-7.918-4.668-.833-7.112z"/></svg>',
    "modrinth": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.252.004a11.78 11.768 0 0 0-8.92 3.73a11 11 0 0 0-2.17 3.11a11.37 11.359 0 0 0-1.16 5.169c0 1.42.17 2.5.6 3.77c.24.759.77 1.899 1.17 2.529a12.3 12.298 0 0 0 8.85 5.639c.44.05 2.54.07 2.76.02c.2-.04.22.1-.26-1.7l-.36-1.37l-1.01-.06a8.5 8.489 0 0 1-5.18-1.8a5.3 5.3 0 0 1-1.3-1.26c0-.05.34-.28.74-.5a37.572 37.545 0 0 1 2.88-1.629c.03 0 .5.45 1.06.98l1 .97l2.07-.43l2.06-.43l1.47-1.47c.8-.8 1.48-1.5 1.48-1.52c0-.09-.42-1.63-.46-1.7c-.04-.06-.2-.03-1.02.18c-.53.13-1.2.3-1.45.4l-.48.15l-.53.53l-.53.53l-.93.1l-.93.07l-.52-.5a2.7 2.7 0 0 1-.96-1.7l-.13-.6l.43-.57c.68-.9.68-.9 1.46-1.1c.4-.1.65-.2.83-.33c.13-.099.65-.579 1.14-1.069l.9-.9l-.7-.7l-.7-.7l-1.95.54c-1.07.3-1.96.53-1.97.53c-.03 0-2.23 2.48-2.63 2.97l-.29.35l.28 1.03c.16.56.3 1.16.31 1.34l.03.3l-.34.23c-.37.23-2.22 1.3-2.84 1.63c-.36.2-.37.2-.44.1c-.08-.1-.23-.6-.32-1.03c-.18-.86-.17-2.75.02-3.73a8.84 8.84 0 0 1 7.9-6.93c.43-.03.77-.08.78-.1c.06-.17.5-2.999.47-3.039c-.01-.02-.1-.02-.2-.03Zm3.68.67c-.2 0-.3.1-.37.38c-.06.23-.46 2.42-.46 2.52c0 .04.1.11.22.16a8.51 8.499 0 0 1 2.99 2a8.38 8.379 0 0 1 2.16 3.449a6.9 6.9 0 0 1 .4 2.8c0 1.07 0 1.27-.1 1.73a9.4 9.4 0 0 1-1.76 3.769c-.32.4-.98 1.06-1.37 1.38c-.38.32-1.54 1.1-1.7 1.14c-.1.03-.1.06-.07.26c.03.18.64 2.56.7 2.78l.06.06a12.07 12.058 0 0 0 7.27-9.4c.13-.77.13-2.58 0-3.4a11.96 11.948 0 0 0-5.73-8.578c-.7-.42-2.05-1.06-2.25-1.06Z"/></svg>',
    "back": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.5 3L5.5 8l5 5"/></svg>',
    "github": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 00-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 015 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.57 4.93.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0012 2z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19.59 6.69a4.83 4.83 0 01-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 01-2.88 2.5 2.89 2.89 0 01-2.89-2.89 2.89 2.89 0 012.89-2.89c.28 0 .54.04.79.1v-3.5a6.37 6.37 0 00-.79-.05A6.34 6.34 0 003.15 15.2a6.34 6.34 0 006.34 6.34 6.34 6.34 0 006.34-6.34V8.8a8.26 8.26 0 004.76 1.52V6.86a4.85 4.85 0 01-1-.17z"/></svg>',
    "discord": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.32 4.37A19.8 19.8 0 0015.44 2.8a.08.08 0 00-.08.04c-.21.38-.45.88-.61 1.27a18.27 18.27 0 00-5.5 0c-.16-.4-.4-.89-.61-1.27a.08.08 0 00-.08-.04A19.74 19.74 0 003.68 4.37a.07.07 0 00-.03.03C.54 9.05-.32 13.58.1 18.06a.08.08 0 00.03.06 19.9 19.9 0 005.99 3.03.08.08 0 00.09-.03c.46-.63.87-1.3 1.23-2a.08.08 0 00-.04-.11 13.1 13.1 0 01-1.87-.89.08.08 0 01-.01-.13c.13-.09.25-.19.37-.29a.08.08 0 01.08-.01c3.93 1.79 8.18 1.79 12.07 0a.08.08 0 01.08.01c.12.1.24.2.37.29a.08.08 0 01-.01.13c-.6.35-1.22.65-1.87.89a.08.08 0 00-.04.11c.36.7.77 1.37 1.23 2a.08.08 0 00.09.03 19.84 19.84 0 006-3.03.08.08 0 00.03-.06c.5-5.18-.84-9.68-3.55-13.66a.06.06 0 00-.03-.03zM8.02 15.33c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.34-.96 2.42-2.16 2.42zm7.97 0c-1.18 0-2.16-1.08-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.34-.95 2.42-2.16 2.42z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 00-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 00.5 6.2 31.3 31.3 0 000 12a31.3 31.3 0 00.5 5.8 3 3 0 002.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 002.1-2.1A31.3 31.3 0 0024 12a31.3 31.3 0 00-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>',
    "email": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 014 10 15.3 15.3 0 01-4 10 15.3 15.3 0 01-4-10 15.3 15.3 0 014-10z"/></svg>',
    "bug": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><rect x="5" y="5" width="6" height="8" rx="3"/><path d="M5 7H2M11 7h3M5 10H2M11 10h3M6.5 3.5L5 2M9.5 3.5L11 2"/></svg>',
}


def _d(fr: str, en: str, es: str, de: str, pt: str, it: str) -> dict:
    return {"fr": fr, "en": en, "es": es, "de": de, "pt": pt, "it": it}


PACKS = [
    {
        "id": "ExtraHyperSurvival", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "survival",
        "desc": _d(
            "Le pack tout-en-un combinant les modules ExtraSurvival sans aucun conflit de loot tables.",
            "All-in-one bundle combining all ExtraSurvival modules with zero loot table conflicts.",
            "Paquete todo-en-uno con todos los módulos ExtraSurvival sin conflictos de botín.",
            "Das Komplettpaket mit allen ExtraSurvival-Modulen ohne Loot-Table-Konflikte.",
            "Pacote completo unindo todos os módulos ExtraSurvival sem conflitos de loot.",
            "Il pacchetto completo che unisce tutti i moduli ExtraSurvival senza conflitti.",
        ),
        "long_desc": _d(
            "ExtraHyperSurvival rassemble l'ensemble des modules Extra* en une seule archive prête pour la survie et le multijoueur. ExtraMobHeads et ExtraMobEggDrops sont fusionnés proprement et chaque module reste activable ou désactivable par commande.",
            "ExtraHyperSurvival combines every Extra* survival module into one conflict-free archive. ExtraMobHeads and ExtraMobEggDrops are merged cleanly alongside all utility, PvP, and world mechanics.",
            "ExtraHyperSurvival combina todos los módulos Extra* en un archivo limpio y sin conflictos de botín, permitiendo activar o desactivar cada función por comando.",
            "ExtraHyperSurvival vereint alle Extra*-Module konfliktfrei in einem Archiv; jedes Modul lässt sich weiterhin einzeln per Befehl steuern.",
            "ExtraHyperSurvival combina todos os módulos Extra* em um arquivo único sem conflitos de loot, mantendo cada módulo controlável por comando.",
            "ExtraHyperSurvival riunisce tutti i moduli Extra* in un unico archivio privo di conflitti, mantenendo ogni funzione regolabile via comando.",
        ),
        "features": _d(
            ["Inclut tous les modules Extra* en un seul zip", "Aucune collision entre MobHeads et MobEggDrops", "Chaque module activable indépendamment", "Overlays automatiques 1.16 à 26.2+"],
            ["Includes every Extra* module in one archive", "Zero collision between MobHeads and MobEggDrops", "Every module toggled independently", "Automatic overlays for 1.16 to 26.2+"],
            ["Todos los módulos Extra* en un archivo", "Sin conflicto entre MobHeads y MobEggDrops", "Cada módulo configurable por separado", "Compatible 1.16 – 26.2+"],
            ["Alle Extra*-Module in einer Datei", "Kein Konflikt zwischen MobHeads und MobEggDrops", "Jedes Modul einzeln steuerbar", "Overlays für 1.16 bis 26.2+"],
            ["Todos os módulos Extra* em um arquivo", "Sem conflito entre MobHeads e MobEggDrops", "Módulos alternáveis individualmente", "Compatível 1.16 a 26.2+"],
            ["Tutti i moduli Extra* in un unico zip", "Nessun conflitto tra MobHeads e MobEggDrops", "Moduli attivabili singolarmente", "Compatibile 1.16 – 26.2+"],
        ),
        "cmds": ["/function extranophantoms:enable", "/function extraantimobgrief:settings", "/function extracraftrecipes:list", "/function extramultitool:give_diamond"],
    },
    {
        "id": "ExtraNoPhantoms", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "survival",
        "desc": _d(
            "Désactive le spawn naturel et manuel des fantômes avec avertissement dans le chat.",
            "Disables natural and manual phantom spawning with a clear chat warning on spawn egg use.",
            "Desactiva la aparición natural y manual de fantasmas con aviso en el chat.",
            "Deaktiviert natürliches und manuelles Spawnen von Phantomen mit Chat-Hinweis.",
            "Desativa o spawn natural e manual de Phantoms com aviso no chat.",
            "Disabilita lo spawn naturale e manuale dei Phantom con avviso in chat.",
        ),
        "long_desc": _d(
            "Supprime l'apparition nocturne des fantômes et bloque toute tentative manuelle par œuf ou commande tout en prévenant le joueur dans le chat.",
            "Eliminates Phantom annoyance cleanly on solo worlds and servers by disabling doInsomnia spawning and cancelling manual spawn eggs with an informative chat notice.",
            "Elimina la aparición nocturna de fantasmas y cancela el uso manual de huevos generadores mostrando un aviso claro.",
            "Verhindert das Spawnen von Phantomen durch Schlaflosigkeit sowie per Spawn-Ei mit direkter Chat-Meldung.",
            "Elimina o surgimento de Phantoms à noite e bloqueia ovos manuais com mensagem no chat.",
            "Rimuove la generazione notturna dei Phantom e blocca le uova manuali mostrando un avviso.",
        ),
        "features": _d(
            ["Désactive doInsomnia / spawn_phantoms", "Bloque les œufs de spawn et /summon", "Alerte dans le chat lors du clic"],
            ["Disables doInsomnia / spawn_phantoms", "Blocks spawn eggs and /summon", "Chat warning on manual spawn attempt"],
            ["Desactiva doInsomnia / spawn_phantoms", "Bloquea huevos generadores y /summon", "Aviso en el chat"],
            ["Deaktiviert doInsomnia / spawn_phantoms", "Blockiert Spawn-Eier und /summon", "Chat-Warnung bei Versuch"],
            ["Desativa doInsomnia / spawn_phantoms", "Bloqueia ovos de spawn e /summon", "Aviso no chat"],
            ["Disabilita doInsomnia / spawn_phantoms", "Blocca uova e /summon", "Avviso in chat"],
        ),
        "cmds": ["/function extranophantoms:disable", "/function extranophantoms:enable", "/function extranophantoms:status"],
    },
    {
        "id": "ExtraAntiMobGrief", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "survival",
        "desc": _d(
            "Empêche Creepers, Endermen, Ghasts, Withers et Zombies de détruire vos blocs, avec option fantômes.",
            "Prevents Creepers, Endermen, Ghasts, Withers, and Zombies from griefing blocks, with optional phantom toggle.",
            "Evita que Creepers, Endermen, Ghasts y Withers destruyan bloques, con opción de fantasmas.",
            "Verhindert Block-Schäden durch Creeper, Endermen, Ghasts und Wither inkl. Phantom-Option.",
            "Impede Creepers, Endermen, Ghasts e Withers de destruir blocos, com opção de Phantoms.",
            "Impedisce a Creeper, Enderman, Ghast e Wither di distruggere blocchi, con opzione Phantom.",
        ),
        "long_desc": _d(
            "Protège vos bases contre les explosions de Creepers, vols de blocs d'Endermen, boules de Ghast et Withers tout en proposant un menu interactif de réglages incluant une option fantômes (désactivée de base).",
            "Protects builds from Creepers, Endermen, Ghasts, Withers, and door-breaking Zombies without breaking villager farms, complete with an interactive /settings menu.",
            "Protege construcciones de explosiones y mobs destructores manteniendo intactas las granjas, con menú interactivo de ajustes.",
            "Schützt Bauten vor Creeper-Explosionen, Enderman-Blöcken, Ghasts und Withers inkl. interaktivem Einstellungsmenü.",
            "Protege construções contra Creepers, Endermen, Ghasts e Withers com menu interativo de configurações.",
            "Protegge le costruzioni da esplosioni e grief dei mob lasciando intatte le farm dei villager.",
        ),
        "features": _d(
            ["Bloque Creepers, Endermen, Ghasts, Withers et Zombies", "Menu interactif /function extraantimobgrief:settings", "Option fantômes intégrée (désactivée par défaut)"],
            ["Blocks Creepers, Endermen, Ghasts, Withers & Zombies", "Interactive clickable settings menu in chat", "Built-in optional Phantom toggle (OFF by default)"],
            ["Bloquea Creepers, Endermen, Ghasts y Withers", "Menú interactivo en el chat", "Opción de fantasmas incluida"],
            ["Blockiert Creeper, Endermen, Ghasts und Wither", "Interaktives Chat-Menü", "Optionale Phantom-Einstellung"],
            ["Bloqueia Creepers, Endermen, Ghasts e Withers", "Menu interativo no chat", "Opção integrada de Phantoms"],
            ["Blocca Creeper, Enderman, Ghast e Wither", "Menu interattivo in chat", "Opzione Phantom integrata"],
        ),
        "cmds": ["/function extraantimobgrief:settings", "/function extraantimobgrief:phantoms_on", "/function extraantimobgrief:phantoms_off", "/function extraantimobgrief:disable", "/function extraantimobgrief:enable"],
    },
    {
        "id": "ExtraMobHeads", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "drops",
        "desc": _d(
            "Chance équilibrée de drop de tête sur les mobs tués, augmentée par Butin (Looting).",
            "Balanced mob head drops on player kills boosted by Looting while keeping vanilla drops.",
            "Probabilidad equilibrada de obtener cabezas de mobs al derrotarlos con Botín.",
            "Ausgewogene Mob-Kopf-Drops bei Spielerkills, erhöht durch Plünderung.",
            "Chance equilibrada de drop de cabeças de mobs com bônus de Pilhagem.",
            "Drop bilanciato di teste dei mob uccisi dal giocatore con bonus Saccheggio.",
        ),
        "long_desc": _d(
            "Ajoute une table secondaire de drop de tête sur chaque mob tué par un joueur sans supprimer les loots d'origine. Les chances évoluent de 10 % à 35 % avec Butin III et 100 % sur les boss.",
            "Adds a bonus head drop roll onto vanilla mob loot tables triggered only by player kills. Normal drops stay 100% intact while head rates scale from 10% up to 35% with Looting III.",
            "Añade drops de cabezas al botín vanilla conservando el 100 % de los drops normales y escalando con Botín.",
            "Ergänzt Vanilla-Loot-Tables um Mob-Köpfe bei vollem Erhalt normaler Drops.",
            "Adiciona drops de cabeças mantendo 100% dos itens normais do jogo.",
            "Aggiunge teste droppabili mantenendo intatti tutti i drop vanilla.",
        ),
        "features": _d(
            ["10 % à 20 % de base selon le mob (100 % Bosses)", "Bonus Butin (Looting I–III) jusqu'à 35 %", "100 % des loots vanilla conservés"],
            ["10% to 20% base chance by tier (100% Bosses)", "Looting I–III bonus up to 35%", "Preserves 100% of vanilla drops"],
            ["10 % a 20 % base (100 % Jefes)", "Bonus Botín hasta 35 %", "100 % botín vanilla intacto"],
            ["10 % bis 20 % Basis (100 % Bosse)", "Plünderung-Bonus bis 35 %", "Alle Vanilla-Drops erhalten"],
            ["10% a 20% base (100% Chefes)", "Bônus Pilhagem até 35%", "100% dos drops preservados"],
            ["10% – 20% base (100% Boss)", "Bonus Saccheggio fino al 35%", "Drop vanilla preservati"],
        ),
        "cmds": ["Automatic on player kill"],
        "table": (
            ["Category", "Base", "Looting I", "Looting II", "Looting III"],
            [
                ["Common Mobs (Zombie, Skeleton, Creeper, Cow, Pig, Sheep, Chicken...)", "10%", "13%", "16%", "19%"],
                ["Medium Mobs (Blaze, Enderman, Cave Spider, Magma Cube, Piglin...)", "12%", "15%", "18%", "21%"],
                ["Rare Passive / Neutral (Mooshroom, Ocelot, Villager, Witch)", "15%", "19%", "23%", "27%"],
                ["Tough Mobs (Ghast, Iron Golem, Guardian)", "20%", "25%", "30%", "35%"],
                ["Bosses (Ender Dragon, Wither)", "100%", "100%", "100%", "100%"],
            ],
        ),
    },
    {
        "id": "ExtraMobEggDrops", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "drops",
        "desc": _d(
            "Permet d'obtenir l'œuf de spawn officiel de n'importe quel mob avec un taux rare.",
            "Grants a rare chance to drop the official spawn egg for every mob on player kills.",
            "Probabilidad rara de soltar el huevo generador oficial de cualquier mob.",
            "Seltene Chance auf das offizielle Spawn-Ei jedes Mobs bei Spielerkills.",
            "Chance rara de dropar o ovo oficial de qualquer mob ao derrotá-lo.",
            "Rara probabilità di ottenere l'uovo generatore ufficiale di ogni mob.",
        ),
        "long_desc": _d(
            "Couvre les 88 mobs disposant d'un œuf officiel : 12 % de base sur les animaux passifs classiques, 6 % sur les hostiles standards et 3 % sur les mobs élites.",
            "Covers all 88 mobs with official Minecraft spawn eggs: 12% base chance on passive farm animals, 6% on standard hostiles, and 3% on rare/elite mobs, scaled by Looting.",
            "Cubre los 88 mobs con huevo oficial con tasas equilibradas según la rareza y mejoradas con Botín.",
            "Deckt alle 88 Mobs mit offiziellem Spawn-Ei ab, skaliert nach Seltenheit und Plünderung.",
            "Cobre os 88 mobs com ovo oficial com taxas equilibradas e bônus de Pilhagem.",
            "Copre tutti gli 88 mob con uovo ufficiale con probabilità bilanciate e bonus Saccheggio.",
        ),
        "features": _d(
            ["Couvre les 88 mobs à œuf officiel", "12 % sur animaux de ferme (vache, poule, cochon...)", "Boosté par Butin (Looting I–III)"],
            ["Covers all 88 official spawn egg mobs", "12% base on classic farm mobs", "Scaled with Looting I–III"],
            ["Cubre 88 mobs con huevo", "12 % animales de granja", "Escala con Botín"],
            ["Alle 88 Spawn-Ei-Mobs", "12 % Nutztiere", "Erhöht durch Plünderung"],
            ["88 mobs cobertos", "12% animais clássicos", "Aumenta com Pilhagem"],
            ["88 mob supportati", "12% animali comuni", "Scala con Saccheggio"],
        ),
        "cmds": ["Automatic on player kill"],
        "table": (
            ["Mob Tier", "Base", "Looting I", "Looting II", "Looting III"],
            [
                ["Classic Passive & Farm (Cow, Chicken, Pig, Sheep, Horse, Villager...)", "12%", "15%", "18%", "21%"],
                ["Standard Hostile (Creeper, Zombie, Skeleton, Spider, Blaze, Enderman...)", "6%", "8%", "10%", "12%"],
                ["Rare & Elite (Warden, Elder Guardian, Evoker, Ravager...)", "3%", "4%", "5%", "6%"],
            ],
        ),
    },
    {
        "id": "ExtraPlayerHeadDrop", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "drops",
        "desc": _d(
            "Fait tomber la tête du joueur vaincu avec son skin exact lors d'un combat PvP.",
            "Drops the defeated player's head with their live skin during PvP combat.",
            "Suelta la cabeza del jugador derrotado con su skin exacto en PvP.",
            "Lässt den Kopf besiegter Spieler samt aktuellem Skin im PvP fallen.",
            "Dropa a cabeça do jogador derrotado com sua skin no PvP.",
            "Fa cadere la testa del giocatore sconfitto con la sua skin in PvP.",
        ),
        "long_desc": _d(
            "Utilise minecraft:fill_player_head natif pour générer la tête exacte de la victime après chaque élimination PvP.",
            "Uses native minecraft:fill_player_head to reward every PvP elimination with the defeated player's live skin trophy.",
            "Usa minecraft:fill_player_head nativo al vencer a otro jugador en combate.",
            "Nutzt natives minecraft:fill_player_head für echte Spielerkopf-Trophäen.",
            "Usa minecraft:fill_player_head nativo em eliminações PvP.",
            "Usa minecraft:fill_player_head nativo ad ogni uccisione PvP.",
        ),
        "features": _d(
            ["Skin exacte du joueur via fonction native", "Déclenché uniquement sur kill joueur", "Activé/désactivable à chaud"],
            ["Live player skin via native function", "Player kills only", "Hot toggleable anytime"],
            ["Skin real del jugador", "Solo en bajas PvP", "Activable en caliente"],
            ["Echter Spieler-Skin", "Nur bei Spielerkills", "Jederzeit umschaltbar"],
            ["Skin exata do jogador", "Apenas em PvP", "Alternável via comando"],
            ["Skin reale del giocatore", "Solo uccisioni PvP", "Attivabile al volo"],
        ),
        "cmds": ["/function extraplayerheaddrop:disable", "/function extraplayerheaddrop:enable", "/function extraplayerheaddrop:status"],
    },
    {
        "id": "ExtraOldPvP", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "combat",
        "desc": _d(
            "Restaure le PvP spam-click façon Minecraft 1.8 en supprimant le cooldown d'attaque.",
            "Restores 1.8-style spam-click PvP by removing the weapon attack cooldown.",
            "Restaura el PvP estilo 1.8 sin enfriamiento de ataque.",
            "Stellt das 1.8-Spam-Click-PvP ohne Angriffs-Cooldown wieder her.",
            "Restaura o PvP spam-click 1.8 removendo o tempo de recarga.",
            "Ripristina il PvP spam-click 1.8 rimuovendo il cooldown d'attacco.",
        ),
        "long_desc": _d(
            "Règle l'attribut attack_speed à 1024 pour retrouver la vitesse de frappe 1.8 sur toutes les versions modernes, et remet 4.0 proprement lors de la désactivation.",
            "Raises player attack_speed to 1024 to eliminate swing cooldown on modern versions, restoring vanilla 4.0 immediately if disabled.",
            "Elimina el cooldown de ataque ajustando attack_speed a 1024 y restaura 4.0 al desactivar.",
            "Setzt attack_speed auf 1024 für 1.8-Kampfgefühl und stellt beim Deaktivieren 4.0 wieder her.",
            "Define attack_speed em 1024 para PvP clássico e restaura 4.0 ao desativar.",
            "Imposta attack_speed a 1024 eliminando il ritardo di colpo e ripristina 4.0 se disattivato.",
        ),
        "features": _d(
            ["Suppression totale du cooldown d'arme", "Restauration propre à 4.0 sur disable", "Compatible 1.16 à 26.2+"],
            ["Removes weapon cooldown cleanly", "Restores vanilla 4.0 on disable", "Works across 1.16 – 26.2+"],
            ["Sin cooldown de armas", "Restaura 4.0 al desactivar", "Compatible 1.16 – 26.2+"],
            ["Kein Angriffs-Cooldown", "Setzt auf 4.0 zurück", "Kompatibel 1.16 – 26.2+"],
            ["Sem cooldown de ataque", "Restaura 4.0 ao desativar", "Compatível 1.16 – 26.2+"],
            ["Nessun cooldown d'arma", "Ripristina 4.0 su disattivazione", "Compatibile 1.16 – 26.2+"],
        ),
        "cmds": ["/function extraoldpvp:disable", "/function extraoldpvp:enable", "/function extraoldpvp:status"],
    },
    {
        "id": "ExtraMobHealthBar", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "combat",
        "desc": _d(
            "Affiche des cœurs dynamiques au-dessus des mobs frappés puis restaure leur état normal après 5 secondes.",
            "Displays dynamic heart bars above damaged mobs and hides cleanly after 5 seconds.",
            "Muestra corazones de vida sobre los mobs golpeados durante 5 segundos.",
            "Zeigt Lebensherzen über getroffenen Mobs für 5 Sekunden an.",
            "Exibe corações de vida acima de mobs atingidos por 5 segundos.",
            "Mostra cuori di vita sopra i mob colpiti per 5 secondi.",
        ),
        "long_desc": _d(
            "Affiche une barre de cœurs colorés au-dessus des créatures en combat sans jamais modifier vos animaux déjà nommés par étiquette.",
            "Renders dynamic heart bars above struck enemies while never overwriting custom-named pets, disappearing cleanly 5 seconds after combat.",
            "Muestra corazones dinámicos al golpear mobs sin alterar mascotas con etiqueta.",
            "Zeigt farbige Herz-Leisten über Gegnern im Kampf, ohne benannte Haustiere zu verändern.",
            "Mostra corações dinâmicos em combate sem sobrescrever animais nomeados.",
            "Mostra barre di cuori colorati sui nemici colpiti senza alterare animali già rinominati.",
        ),
        "features": _d(
            ["Cœurs reflétant la vie restante", "Respecte les animaux déjà renommés", "Disparition auto après 5 secondes"],
            ["Heart bars matching remaining HP", "Preserves named pets", "Auto-hides after 5 seconds"],
            ["Corazones según la vida", "Respeta mascotas con nombre", "Ocultación tras 5 s"],
            ["Herzen nach verbleibenden HP", "Schützt benannte Tiere", "Blendet nach 5 s aus"],
            ["Corações conforme a vida", "Preserva pets nomeados", "Oculta após 5 s"],
            ["Cuori in base agli HP", "Rispetta animali rinominati", "Scompare dopo 5 s"],
        ),
        "cmds": ["/function extramobhealthbar:disable", "/function extramobhealthbar:enable", "/function extramobhealthbar:status"],
    },
    {
        "id": "ExtraDeathBan", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "combat",
        "desc": _d(
            "Verrouille les joueurs morts 30 min (configurable) en Spectateur sur leur bloc de mort avec Title.",
            "Locks dead players in Spectator on their death block with a live MM:SS countdown title.",
            "Bloquea a jugadores muertos en Espectador sobre su bloque de muerte con contador.",
            "Sperrt gestorbene Spieler im Zuschauermodus am Todesblock mit Countdown-Title.",
            "Prende jogadores mortos em Espectador no bloco da morte com contagem regressiva.",
            "Blocca i giocatori morti in Spettatore sul punto esatto di morte con timer a schermo.",
        ),
        "long_desc": _d(
            "Passe les joueurs décédés en Spectateur bloqués exactement à leur point de mort avec un Title minutes:secondes clair (30m par défaut, presets 5m/10m/30m + déban admin).",
            "Locks defeated players in Spectator mode right on their exact death coordinates with a clean MM:SS Title timer and instant admin unban commands.",
            "Inmoviliza al jugador fallecido en modo Espectador con cuenta regresiva visible y ajustes rápidos.",
            "Fixiert tote Spieler im Zuschauermodus am Todespunkt inklusive MM:SS-Timer und Admin-Befehlen.",
            "Mantém jogadores mortos em Espectador no local exato com timer MM:SS na tela.",
            "Blocca in modalità Spettatore alle coordinate di morte con Title MM:SS e comandi admin.",
        ),
        "features": _d(
            ["Title MM:SS en temps réel", "Position figée au bloc exact de mort", "Presets 5m / 10m / 30m + unban_all"],
            ["Clean live MM:SS countdown title", "Locked at exact death block", "5m / 10m / 30m presets + unban_all"],
            ["Título MM:SS en vivo", "Fijo en el punto de muerte", "Presets 5m / 10m / 30m"],
            ["Sauberer MM:SS-Countdown", "Am Todesblock fixiert", "Presets 5m / 10m / 30m"],
            ["Timer MM:SS na tela", "Fixado no bloco de morte", "Presets 5m / 10m / 30m"],
            ["Timer MM:SS a schermo", "Bloccato sul punto di morte", "Preset 5m / 10m / 30m"],
        ),
        "cmds": ["/function extradeathban:set_30m", "/function extradeathban:set_10m", "/function extradeathban:set_5m", "/function extradeathban:unban_all"],
    },
    {
        "id": "ExtraMultitool", "type": "datapack", "edition": "java", "vmin": 3, "vmax": 10, "cat": "utility",
        "desc": _d(
            "OmniTool (Pierre à Netherite) qui s'adapte en Pioche, Hache, Pelle, Houe ou Épée en gardant les enchants.",
            "Adaptive OmniTool (Stone to Netherite) switching cleanly between Pickaxe, Axe, Shovel, Hoe & Sword keeping enchants.",
            "OmniTool inteligente que cambia entre Pico, Hacha, Pala, Azada y Espada manteniendo encantamientos.",
            "Adaptives OmniTool wechselt automatisch zwischen Werkzeugen und Schwert samt Verzauberungen.",
            "OmniTool adaptável que alterna entre ferramentas e espada preservando encantamentos.",
            "OmniTool intelligente che cambia strumento in base al bersaglio mantenendo incantesimi.",
        ),
        "long_desc": _d(
            "Un seul outil coloré avec lore dédié : passe en Hache sur le bois, Pelle sur terre/sable, Houe sur feuilles/cultures, Épée sur les mobs et Pioche par défaut tout en conservant 100 % des enchantements et de la durabilité.",
            "One colored OmniTool available in Stone, Iron, Diamond, and Netherite tiers: automatically morphs for wood, dirt, leaves, combat, or stone while preserving 100% of durability and enchantments.",
            "Herramienta única en 4 niveles que se adapta al objetivo conservando durabilidad y encantamientos.",
            "Ein Werkzeug in 4 Stufen (Stein bis Netherit), das Haltbarkeit und Verzauberungen beim Wechsel behält.",
            "Ferramenta única em 4 materiais mantendo 100% dos encantamentos e durabilidade.",
            "Strumento unico in 4 materiali che conserva il 100% di durabilità e incantesimi.",
        ),
        "features": _d(
            ["Adaptation instantanée bloc & mob", "Conservation 100 % enchants et durabilité", "4 tiers : Pierre, Fer, Diamant, Netherite"],
            ["Instant block & mob adaptation", "100% enchants & durability kept", "Stone, Iron, Diamond & Netherite"],
            ["Adaptación al instante", "Conserva enchants y durabilidad", "4 niveles de material"],
            ["Sofortige Anpassung", "Behält Verzauberung & Haltbarkeit", "4 Materialstufen"],
            ["Adaptação instantânea", "Mantém encantamentos e durabilidade", "4 níveis de material"],
            ["Adattamento istantaneo", "Conserva incantesimi e durabilità", "4 livelli di materiale"],
        ),
        "cmds": ["/function extramultitool:give_stone", "/function extramultitool:give_iron", "/function extramultitool:give_diamond", "/function extramultitool:give_netherite"],
    },
    {
        "id": "ExtraEnderPocket", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "utility",
        "desc": _d(
            "Objet Ender Pocket non-posable pour ouvrir un stockage portable partout, y compris Nether et End.",
            "Non-placeable Ender Pocket item opening portable storage anywhere, including Nether & End.",
            "Objeto Ender Pocket no colocable para abrir almacenamiento portátil en cualquier dimensión.",
            "Nicht platzierbares Ender-Pocket-Item für mobiles Inventar in jeder Dimension.",
            "Item Ender Pocket não colocável para abrir baú portátil em qualquer dimensão.",
            "Oggetto Ender Pocket non piazzabile per aprire spazio portatile in ogni dimensione.",
        ),
        "long_desc": _d(
            "Contrairement aux coffres posables sujets aux bugs contre les murs, l'Ender Pocket est un item dédié impossible à poser par erreur et fonctionnel d'un clic droit partout.",
            "Uses a custom non-placeable item so you never place accidental chest blocks in walls; right-click in the Overworld, Nether, or End to access portable storage cleanly.",
            "Item personalizado imposible de colocar como bloque que abre inventario portátil con clic derecho.",
            "Spezielles Item statt Block — Öffnen per Rechtsklick in Overworld, Nether und End ohne Fehlklick.",
            "Item exclusivo impossível de colocar como bloco, acessível com clique direito em qualquer dimensão.",
            "Oggetto dedicato impossibile da piazzare per errore, usabile con clic destro ovunque.",
        ),
        "features": _d(
            ["Impossible à poser comme bloc", "Fonctionne Overworld, Nether et End", "Commande de give directe"],
            ["Cannot be placed as a block", "Works in Overworld, Nether & End", "Direct give command"],
            ["No colocable como bloque", "Todas las dimensiones", "Comando give directo"],
            ["Kein versehentliches Platzieren", "Alle Dimensionen", "Direkter Give-Befehl"],
            ["Não pode ser colocado", "Todas as dimensões", "Comando give direto"],
            ["Non piazzabile come blocco", "Tutte le dimensioni", "Comando give diretto"],
        ),
        "cmds": ["/function extraenderpocket:give", "/function extraenderpocket:disable", "/function extraenderpocket:enable"],
    },
    {
        "id": "ExtraStackUnlocker", "type": "datapack", "edition": "java", "vmin": 7, "vmax": 10, "cat": "utility",
        "desc": _d(
            "Débloque les stacks jusqu'à 64 ou 99 pour perles d'ender, potions, livres enchantés, totems, etc.",
            "Unlocks stack sizes up to 64 or 99 for Ender Pearls, Potions, Enchanted Books & Totems.",
            "Desbloquea stacks hasta 64 o 99 para perlas, pociones, libros encantados y tótems.",
            "Erhöht Stack-Größen auf 64 oder 99 für Enderperlen, Tränke, Bücher und Totems.",
            "Desbloqueia stacks até 64 ou 99 para pérolas, poções, livros encantados e totens.",
            "Sblocca stack fino a 64 o 99 per perle dell'End, pozioni, libri incantati e totem.",
        ),
        "long_desc": _d(
            "Relève automatiquement la limite des items limités à 1 ou 16 (perles, boules de neige, potions, livres, totems, seaux) avec presets instantanés 16 / 64 / 99.",
            "Automatically unlocks vanilla stack limits (Ender Pearls, Snowballs, Potions, Books, Totems, Buckets) up to 64 or 99 with live preset commands.",
            "Amplía los stacks en tu inventario a 64 o 99 con comandos instantáneos.",
            "Hebt Vanilla-Stack-Limits automatisch auf 64 oder 99 an.",
            "Amplia o tamanho máximo de itens empilháveis com comandos rápidos.",
            "Espande i limiti degli oggetti non impilabili fino a 64 o 99 in tempo reale.",
        ),
        "features": _d(
            ["Presets rapides : 16, 64 ou 99", "Appliqué automatiquement dans l'inventaire", "Perles, potions, livres enchantés, totems..."],
            ["Quick presets: 16, 64, or 99", "Applied automatically in inventory", "Pearls, Potions, Books, Totems..."],
            ["Modos 16, 64 o 99", "Aplicación automática", "Perlas, pociones, libros, tótems..."],
            ["Presets 16, 64 oder 99", "Automatisch angewendet", "Perlen, Tränke, Bücher, Totems..."],
            ["Predefinições 16, 64 ou 99", "Aplicado no inventário", "Pérolas, poções, livros, totens..."],
            ["Preset 16, 64 o 99", "Applicazione automatica", "Perle, pozioni, libri, totem..."],
        ),
        "cmds": ["/function extrastackunlocker:set_64", "/function extrastackunlocker:set_99", "/function extrastackunlocker:set_16"],
    },
    {
        "id": "ExtraMineableSpawner", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "utility",
        "desc": _d(
            "Permet de miner les spawners à la pioche en conservant le type de mob.",
            "Allows mining Monster Spawners while keeping their exact mob type when placed back.",
            "Permite picar spawners conservando el tipo de mob al recolocarlos.",
            "Ermöglicht das Abbauen von Spawnern unter Beibehaltung des Mob-Typs.",
            "Permite minerar spawners preservando o mob interno.",
            "Permette di scavare gli spawner conservando il tipo di mob.",
        ),
        "long_desc": _d(
            "Récupérez les spawners de donjons à la pioche tout en sauvegardant les données SpawnData du mob afin de les reposer dans votre base.",
            "Mine dungeon spawners with any pickaxe while preserving their SpawnData entity tag so they spawn the exact same creature when placed elsewhere.",
            "Recoge spawners de mazmorras con tu pico conservando el mob exacto.",
            "Baue Spawner mit der Spitzhacke ab und behalte exakt denselben Mob beim Platzieren.",
            "Recolha spawners com picareta mantendo a criatura exata ao reposicionar.",
            "Estrai gli spawner dei dungeon mantenendo intatta la creatura generata.",
        ),
        "features": _d(
            ["Conserve les données SpawnData du mob", "Compatible toute pioche", "Support 1.16 – 26.2+"],
            ["Preserves mob SpawnData", "Pickaxe compatible", "Supports 1.16 – 26.2+"],
            ["Conserva datos del mob", "Compatible con picos", "Soporte 1.16 – 26.2+"],
            ["Behält Mob-Daten", "Spitzhacken-kompatibel", "Support 1.16 – 26.2+"],
            ["Preserva dados do mob", "Funciona com picaretas", "Suporte 1.16 – 26.2+"],
            ["Conserva dati del mob", "Compatibile con picconi", "Supporto 1.16 – 26.2+"],
        ),
        "cmds": ["/function extramineablespawner:disable", "/function extramineablespawner:enable", "/function extramineablespawner:status"],
    },
    {
        "id": "ExtraSleepAnytime", "type": "datapack", "edition": "java", "vmin": 3, "vmax": 10, "cat": "survival",
        "desc": _d(
            "Cliquez sur un lit à tout moment (même en plein jour) pour passer directement une journée.",
            "Click a bed anytime (even in daytime) to skip a full day (+24000 ticks) and clear weather.",
            "Haz clic en una cama a cualquier hora (incluso de día) para avanzar un día.",
            "Klicke jederzeit auf ein Bett (auch tagsüber), um einen ganzen Tag zu überspringen.",
            "Clique na cama a qualquer hora (mesmo de dia) para avançar um dia inteiro.",
            "Clicca su un letto in qualsiasi momento (anche di giorno) per saltare un giorno.",
        ),
        "long_desc": _d(
            "Passe instantanément +24 000 ticks et nettoie la pluie dès que vous cliquez sur un lit, de jour comme de nuit.",
            "Advances the world clock by +24,000 ticks and clears storms immediately whenever you interact with a bed—even at noon.",
            "Avanza +24000 ticks y despeja el clima al usar una cama en cualquier momento.",
            "Überspringt sofort +24000 Ticks und klärt das Wetter bei jedem Bettklick.",
            "Avança +24000 ticks e limpa o tempo ao clicar em uma cama a qualquer hora.",
            "Avanza di +24000 tick e schiarisce il cielo ad ogni clic sul letto.",
        ),
        "features": _d(
            ["Passe +24000 ticks même de jour", "Dégage pluie et orages", "Règle playersSleepingPercentage à 0"],
            ["Advances +24000 ticks even in daytime", "Clears rain and storms", "Sets playersSleepingPercentage to 0"],
            ["Avanza +24000 ticks de día", "Despeja tormentas", "playersSleepingPercentage en 0"],
            ["+24000 Ticks auch am Tag", "Klärt Regen", "playersSleepingPercentage = 0"],
            ["Avança +24000 ticks de dia", "Limpa chuva", "playersSleepingPercentage = 0"],
            ["+24000 tick anche di giorno", "Pulisce pioggia", "playersSleepingPercentage a 0"],
        ),
        "cmds": ["/function extrasleepanytime:disable", "/function extrasleepanytime:enable", "/function extrasleepanytime:status"],
    },
    {
        "id": "ExtraNoLocateBar", "type": "datapack", "edition": "java", "vmin": 9, "vmax": 10, "cat": "survival",
        "desc": _d(
            "Désactive automatiquement la Locator Bar multijoueur ajoutée en 1.21.6+.",
            "Automatically disables the 1.21.6+ multiplayer Locator Bar gamerule by default.",
            "Desactiva automáticamente la Locator Bar multijugador de la 1.21.6+.",
            "Deaktiviert standardmäßig die Multiplayer-Locator-Bar ab Version 1.21.6+.",
            "Desativa automaticamente a Locator Bar multijogador a partir da 1.21.6+.",
            "Disattiva automaticamente la Locator Bar multigiocatore dalla 1.21.6+.",
        ),
        "long_desc": _d(
            "Désactive locatorBar / locator_bar dès le démarrage pour garder les bases et positions privées sur serveurs Survie, PvP et UHC.",
            "Automatically turns off both locatorBar and locator_bar gamerules on startup to keep secret bases hidden in SMPs and UHC matches.",
            "Desactiva locatorBar y locator_bar automáticamente para proteger ubicaciones secretas.",
            "Schaltet locatorBar / locator_bar automatisch ab für geheime Basen im Multiplayer.",
            "Desliga locatorBar e locator_bar no início para proteger bases secretas.",
            "Spegne automaticamente locatorBar e locator_bar all'avvio per server privati o PvP.",
        ),
        "features": _d(
            ["Gère locatorBar et locator_bar", "Idéal PvP / UHC / Survie secrète", "Réactivable par commande"],
            ["Handles locatorBar & locator_bar", "Built for PvP, UHC & SMP", "Toggleable via command"],
            ["Compatible locatorBar / locator_bar", "Ideal PvP / UHC", "Reversible"],
            ["Unterstützt locatorBar & locator_bar", "Für PvP / UHC", "Umschaltbar"],
            ["Suporta locatorBar e locator_bar", "Ideal PvP / UHC", "Reversível"],
            ["Supporta locatorBar e locator_bar", "Ideale PvP / UHC", "Attivabile via comando"],
        ),
        "cmds": ["/function extranolocatebar:disable", "/function extranolocatebar:enable", "/function extranolocatebar:status"],
    },
    {
        "id": "ExtraWorldHeight", "type": "datapack", "edition": "java", "vmin": 4, "vmax": 10, "cat": "world",
        "desc": _d(
            "Étend la hauteur de construction de Y=-2032 à Y=+2031 avec portée de pose réglable.",
            "Expands Overworld build height from Y=-2032 to Y=+2031 (4064 blocks) with configurable reach.",
            "Expande la altura de construcción de Y=-2032 a Y=+2031 con alcance configurable.",
            "Erweitert Bauhöhe auf Y=-2032 bis Y=+2031 (4064 Blöcke) mit einstellbarer Reichweite.",
            "Expande a altura de construção de Y=-2032 até Y=+2031 com alcance ajustável.",
            "Espande l'altezza di costruzione da Y=-2032 a Y=+2031 con portata regolabile.",
        ),
        "long_desc": _d(
            "Débloque la plage verticale maximale autorisée en Overworld (4 064 blocs de haut) ainsi que des commandes pour ajuster la portée de pose de blocs (8, 12 ou 20 blocs).",
            "Unlocks the maximum vanilla datapack dimension height (-2032 to +2031) plus convenient player block-reach presets (8, 12, or 20 blocks).",
            "Desbloquea 4064 bloques de altura total más ajustes de alcance de construcción.",
            "Schaltet volle 4064 Blöcke Höhe frei inklusive einstellbarer Baureichweite.",
            "Libera 4064 blocos de altura total e predefinições de alcance de construção.",
            "Sblocca 4064 blocchi verticali totali con preset di portata in costruzione.",
        ),
        "features": _d(
            ["Limites maximales Y=-2032 à Y=+2031", "Portée de pose réglable (8, 12, 20)", "Conçu pour mondes 1.18 – 26.2+"],
            ["Full Y=-2032 to +2031 bounds", "Reach presets (8, 12, 20 blocks)", "For 1.18 – 26.2+ worlds"],
            ["Límites Y=-2032 a +2031", "Alcance configurable", "Para mundos 1.18 – 26.2+"],
            ["Grenzen Y=-2032 bis +2031", "Baureichweite einstellbar", "Für Welten 1.18 – 26.2+"],
            ["Limites Y=-2032 a +2031", "Alcance configurável", "Mundos 1.18 – 26.2+"],
            ["Limiti Y=-2032 a +2031", "Portata regolabile", "Mondi 1.18 – 26.2+"],
        ),
        "cmds": ["/function extraworldheight:reach_8", "/function extraworldheight:reach_12", "/function extraworldheight:reach_20", "/function extraworldheight:reach_default"],
    },
    {
        "id": "ExtraCraftRecipes", "type": "datapack", "edition": "java", "vmin": 5, "vmax": 10, "cat": "world",
        "desc": _d(
            "Ajoute 23 recettes endgame exigeantes (Élytres, Trident, Totem, Spawner...) dans le livre de recettes.",
            "Adds 23 challenging endgame recipes (Elytra, Trident, Totem, Spawner...) unlocked in the recipe book.",
            "Añade 23 recetas endgame difíciles visibles en el libro de recetas.",
            "Fügt 23 Endgame-Rezepte direkt im Rezeptbuch hinzu.",
            "Adiciona 23 receitas endgame diretamente no livro de receitas.",
            "Aggiunge 23 ricette endgame sbloccate automaticamente nel ricettario.",
        ),
        "long_desc": _d(
            "Débloque 23 recettes exigeantes et équilibrées (Élytres, Trident, Totem, Pomme d'or enchantée, Spawner, Disques...) directement dans le livre de recettes.",
            "Adds 23 balanced endgame recipes (Elytra, Trident, Totem of Undying, Enchanted Golden Apple, Spawner, Music Discs...) unlocked automatically in your Crafting Table book.",
            "Añade 23 recetas equilibradas desbloqueadas automáticamente en la mesa de crafteo.",
            "23 ausgewogene Endgame-Rezepte direkt im Werkbank-Rezeptbuch.",
            "23 receitas endgame equilibradas liberadas no livro de receitas.",
            "23 ricette bilanciate sbloccate automaticamente sul banco da lavoro.",
        ),
        "features": _d(
            ["Déblocage automatique dans le livre de recettes", "23 recettes endgame équilibrées", "Grilles 3×3 détaillées ci-dessous"],
            ["Auto-unlocked in Recipe Book", "23 balanced endgame recipes", "Full 3×3 visual grids below"],
            ["Desbloqueo automático", "23 recetas endgame", "Grillas 3×3 abajo"],
            ["Automatisch freigeschaltet", "23 Endgame-Rezepte", "Alle 3×3 Rezepte unten"],
            ["Desbloqueio automático", "23 receitas endgame", "Grades 3×3 abaixo"],
            ["Sblocco automatico", "23 ricette endgame", "Griglie 3×3 sotto"],
        ),
        "cmds": ["/function extracraftrecipes:list", "/function extracraftrecipes:enable", "/function extracraftrecipes:disable"],
    },
    {
        "id": "ExtraLetterHeads", "type": "datapack", "edition": "java", "vmin": 2, "vmax": 10, "cat": "world",
        "desc": _d(
            "Têtes décoratives de lettres (A–Z), chiffres (0–9) et symboles sur 52 thèmes Minecraft via /function.",
            "Decorative alphabet letters (A–Z), numbers (0–9), and symbol player heads across 52 themes via /function.",
            "Cabezas decorativas de letras (A–Z), números y símbolos en 52 estilos de bloques vía /function.",
            "Dekorative Buchstaben- (A–Z), Zahlen- und Symbol-Köpfe in 52 Block-Stilen per /function.",
            "Cabeças decorativas de letras (A–Z), números e símbolos em 52 temas de blocos via /function.",
            "Teste decorative con lettere (A–Z), numeri e simboli in 52 stili di blocchi tramite /function.",
        ),
        "long_desc": _d(
            "Réunit 2 748+ têtes de lettres A–Z, chiffres 0–9 et symboles vérifiés sur 52 thèmes (Oak, Birch, Quartz, Cleanstone, Gold, Diamond, Rainbow, etc.). Obtenez une tête précise, tout un thème, une lettre dans tous les styles, ou l'ensemble avec /function extraletterheads:give_all.",
            "Collects 2,748+ verified textures.minecraft.net alphabet, number, and symbol heads across 52 Minecraft block themes. Summon by theme, by single letter/character, across all styles, or spawn pre-filled A–Z Shulker Boxes via give_all / give_tout.",
            "Reúne más de 2748 cabezas verificadas de letras, números y símbolos en 52 estilos con comandos por tema, por carácter y give_all en Shulkers.",
            "Bietet 2.748+ verifizierte Buchstaben-, Zahlen- und Symbol-Köpfe in 52 Block-Themes mit Funktionen pro Theme, Buchstabe und give_all-Shulkern.",
            "Reúne mais de 2.748 cabeças verificadas de letras, números e símbolos em 52 temas com comandos por tema, letra e give_all.",
            "Raccoglie oltre 2.748 teste verificate di lettere, numeri e simboli in 52 temi con comandi per stile, carattere e give_all.",
        ),
        "features": _d(
            ["52 thèmes complets (Oak, Quartz, Gold, Diamond, Rainbow...)", "Menu cliquable dans le chat /function extraletterheads:list", "Commandes par thème, par lettre, par caractère & give_all / give_tout", "Compatible Java 1.16 – 26.2+"],
            ["52 complete themes (Oak, Quartz, Gold, Diamond, Rainbow...)", "Interactive clickable menu via /function extraletterheads:list", "Commands by theme, by letter, by char & give_all / give_tout", "Compatible Java 1.16 – 26.2+"],
            ["52 temas completos A–Z", "Menú interactivo en el chat", "Comandos por tema, letra, símbolo y give_all", "Compatible Java 1.16 – 26.2+"],
            ["52 vollständige A–Z-Themes", "Klickbares Chat-Menü", "Befehle nach Theme, Buchstabe, Zeichen & give_all", "Kompatibel Java 1.16 – 26.2+"],
            ["52 temas completos A–Z", "Menu clicável no chat", "Comandos por tema, letra, símbolo e give_all", "Compatível Java 1.16 – 26.2+"],
            ["52 temi completi A–Z", "Menu interattivo in chat", "Comandi per tema, lettera, simbolo e give_all", "Compatibile Java 1.16 – 26.2+"],
        ),
        "cmds": [
            "/function extraletterheads:list",
            "/function extraletterheads:give_all",
            "/function extraletterheads:give_tout",
            "/function extraletterheads:theme/oak",
            "/function extraletterheads:oak/a",
            "/function extraletterheads:letter/a",
            "/function extraletterheads:char/question",
        ],
    },
]

TEXTURES = [
    {
        "id": "HyperXray", "name": "HyperXray", "slug": "hyperxray", "repo": "HyperXray",
        "type": "texture", "edition": "java", "vmin": 0, "vmax": 10, "cat": "utility",
        "desc": _d(
            "X-Ray haute visibilité : minerais détourés en couleur, grottes wireframe, fullbright et support Sodium.",
            "High-visibility X-Ray with colored ore outlines, subtle cave wireframes, fullbright & Sodium support.",
            "X-Ray limpio con bordes de minerales, cuevas wireframe y compatibilidad Sodium.",
            "Sauberes X-Ray mit Erzkonturen, Höhlen-Wireframes und Sodium-Kompatibilität.",
            "X-Ray limpo com contornos de minérios, cavernas wireframe e suporte Sodium.",
            "X-Ray ad alta visibilità con bordi colorati, grotte wireframe e supporto Sodium.",
        ),
        "long_desc": _d(
            "Conserve les textures officielles Minecraft sur les minerais avec une bordure colorée d'un pixel, affiche les sols et grottes en wireframe fin 0,35 px pour voir où vous marchez, et supporte le fullbright natif 1.21.2+ ainsi que Sodium et OptiFine.",
            "Preserves recognizable official Minecraft ore textures enhanced with crisp 1px colored borders, shows 0.35px terrain and cave wireframes so you always see solid ground, and supports native fullbright, Sodium, and OptiFine across 1.8 – 26.2+.",
            "Mantiene texturas oficiales con bordes de color en minerales, cuevas wireframe de 0.35 px para orientarse y compatibilidad total con Sodium y OptiFine.",
            "Kombiniert offizielle Erztexturen mit farbigen 1px-Umrissen, feinen Höhlen-Wireframes zur Orientierung sowie nativem Fullbright unter Sodium und OptiFine.",
            "Mantém texturas oficiais com contornos coloridos nos minérios, cavernas em wireframe 0,35 px e total compatibilidade com Sodium e OptiFine.",
            "Mantiene le texture ufficiali con contorni colorati sui minerali, grotte wireframe per orientarsi e piena compatibilità Sodium e OptiFine.",
        ),
        "features": _d(
            ["Minerais vanilla + bordure colorée nette", "Grottes et sols en wireframe fin 0,35 px", "Fullbright natif (1.21.2+) & lightmaps OptiFine", "Compatible Sodium, Vanilla & Forge"],
            ["Official ore textures + 1px colored outline", "0.35px cave & floor wireframes", "Native light_emission + OptiFine lightmaps", "Zero shader conflicts — Sodium ready"],
            ["Texturas oficiales + borde", "Cuevas wireframe", "Fullbright nativo + OptiFine", "Compatible Sodium"],
            ["Offizielle Texturen + Rand", "Höhlen-Wireframes", "Natives Fullbright + OptiFine", "Sodium-kompatibel"],
            ["Texturas oficiais + borda", "Cavernas wireframe", "Fullbright nativo + OptiFine", "Compatível Sodium"],
            ["Texture ufficiali + bordo", "Grotte wireframe", "Fullbright nativo + OptiFine", "Compatibile Sodium"],
        ),
        "cmds": ["Options → Resource Packs → Enable HyperXray (1.8 – 26.2+)"],
        "table": (
            ["Ore / Block", "Outline Color"],
            [
                ["Diamond Ore & Deepslate Diamond", "Cyan"],
                ["Emerald Ore & Deepslate Emerald", "Bright Green"],
                ["Gold Ore / Nether Gold / Gilded Blackstone", "Gold"],
                ["Ancient Debris", "Amber Orange"],
                ["Iron / Copper / Redstone / Lapis / Coal / Quartz", "Peach / Copper / Crimson / Blue / Silver / White"],
                ["Amethyst Block & Budding Amethyst", "Violet"],
            ],
        ),
    },
    {
        "id": "HyperFonts", "name": "HyperFonts", "slug": "hyperfonts", "repo": "HyperFonts",
        "type": "texture", "edition": "java", "vmin": 0, "vmax": 10, "cat": "utility",
        "desc": _d(
            "12 polices lissées (MinecraftHD, Fantasy, Brush, PvP, Roboto, Arial...) avec symboles serveurs 4x HD.",
            "12 smoothed custom fonts (MinecraftHD, Fantasy, Brush, PvP, Roboto, Arial...) with 4x HD server symbols.",
            "12 fuentes suavizadas (MinecraftHD, Fantasy, Brush, PvP, Roboto...) y símbolos 4x HD.",
            "12 geglättete Schriftarten (MinecraftHD, Fantasy, Brush, PvP, Roboto...) mit 4x HD Symbolen.",
            "12 fontes suavizadas (MinecraftHD, Fantasy, Brush, PvP, Roboto...) com símbolos 4x HD.",
            "12 font levigati (MinecraftHD, Fantasy, Brush, PvP, Roboto...) con simboli 4x HD.",
        ),
        "long_desc": _d(
            "Propose 12 polices lissées et créditées (MinecraftHD, Fantasy Cinzel, Brush Caveat, Montserrat, Playfair Serif, PvP Cyberpunk, CyberHUD, Roboto, Arial, Handwriting, Rounded et SpaceTech) téléchargeables directement ici, tout en préservant les symboles vanilla en 4× Scale2x.",
            "Ships 12 clean, credited custom font packs (MinecraftHD, Fantasy Cinzel, Brush Caveat, Montserrat, Playfair Serif, PvP Cyberpunk, CyberHUD, Roboto, Arial, Handwriting, Rounded, and SpaceTech) for direct download while preserving 4x Scale2x tintable vanilla server symbols.",
            "Incluye 12 tipografías limpias descargables directamente preservando símbolos y colores en servidores.",
            "Bietet 12 geglättete Schriftstile zum direkten Download samt 4x-Scale2x-Symbolen.",
            "Traz 12 estilos de fonte suavizados para download direto mantendo símbolos em servidores.",
            "Include 12 stili di font levigati scaricabili direttamente preservando i simboli server.",
        ),
        "features": _d(
            ["12 styles de police lissés (sans-serif, serif, fantasy, manuscrite)", "Téléchargement direct avec aperçu en direct", "Symboles vanilla en 4× Scale2x & crédits fonderies", "Builds 1.8 à 26.2+"],
            ["12 smoothed font styles (sans, serif, fantasy, handwritten)", "Direct download with live font preview", "4x Scale2x tintable symbols & full foundry credits", "1.8 through 26.2+ supported"],
            ["12 estilos suavizados", "Descarga directa con vista previa", "Símbolos 4x HD y créditos", "Soporte 1.8 – 26.2+"],
            ["12 geglättete Stile", "Direkt-Download mit Vorschau", "4x Scale2x Symbole & Credits", "Unterstützt 1.8 – 26.2+"],
            ["12 estilos suavizados", "Download direto com prévia", "Símbolos 4x HD e créditos", "Suporte 1.8 – 26.2+"],
            ["12 stili levigati", "Download diretto con anteprima", "Simboli 4x HD e crediti", "Supporto 1.8 – 26.2+"],
        ),
        "cmds": ["Click 'Choose Font' above to preview and download any .zip directly"],
        "table": (
            ["Font Archive", "Base Typography", "Foundry / Author & License"],
            [
                ["HyperFonts-MinecraftHD.zip", "Pixelify Sans", "Stefie Justprince (SIL OFL 1.1)"],
                ["HyperFonts-Fantasy.zip", "Cinzel", "Natanael Gama / Ndiscovered (SIL OFL 1.1)"],
                ["HyperFonts-Brush.zip", "Caveat", "Pablo Impallari & Cyreal (SIL OFL 1.1)"],
                ["HyperFonts-Montserrat.zip", "Montserrat", "Julieta Ulanovsky / ZkySky (SIL OFL 1.1)"],
                ["HyperFonts-Serif.zip", "Playfair Display", "Claus Eggers Sørensen (SIL OFL 1.1)"],
                ["HyperFonts-PvP.zip", "Oxanium", "Severin Meyer (SIL OFL 1.1)"],
                ["HyperFonts-CyberHUD.zip", "Orbitron", "Matt McInerney (SIL OFL 1.1)"],
                ["HyperFonts-Roboto.zip", "Roboto", "Christian Robertson / Google Fonts (Apache 2.0)"],
                ["HyperFonts-Arial.zip", "Arimo", "Steve Matteson / Google Fonts (Apache 2.0)"],
                ["HyperFonts-Handwriting.zip", "Patrick Hand", "Patrick Wagesreiter (SIL OFL 1.1)"],
                ["HyperFonts-Rounded.zip", "Fredoka", "Milena Brandao / Hafonton (SIL OFL 1.1)"],
                ["HyperFonts-SpaceTech.zip", "Space Grotesk", "Florian Karsten (SIL OFL 1.1)"],
            ],
        ),
        "extra_img": "../assets/hyperfonts_preview.png",
    },
    {
        "id": "HyperBetterGrass", "name": "HyperBetterGrass", "slug": "hyperbettergrass", "repo": "HyperBetterGrass",
        "type": "texture", "edition": "java", "vmin": 0, "vmax": 10, "cat": "world",
        "desc": _d(
            "Style Fast Better Grass étendu à l'Overworld et au Nether (Nylium) avec textures 100 % vanilla.",
            "Fast Better Grass style extended to Overworld terrain and Nether Nylium using pure vanilla textures.",
            "Estilo Fast Better Grass para Overworld y Nylium del Nether con texturas vanilla.",
            "Fast-Better-Grass-Stil für Overworld und Nether-Nylium mit Vanilla-Texturen.",
            "Estilo Fast Better Grass para Overworld e Nylium do Nether com texturas vanilla.",
            "Stile Fast Better Grass esteso a Overworld e Nether Nylium con texture vanilla.",
        ),
        "long_desc": _d(
            "Apporte l'effet continu Fast Better Grass sans mod grâce à des modèles JSON légers qui utilisent directement les textures de votre jeu ou de votre pack principal, en couvrant herbe, podzol, mycélium, chemins, terres labourées et Nylium du Nether.",
            "Delivers seamless Fast Better Grass visuals in Vanilla and Sodium via clean JSON block models that inherit whatever textures lie underneath—covering Overworld grass/paths/farmland plus Crimson & Warped Nylium.",
            "Aplica el estilo Fast Better Grass usando modelos JSON ligeros en Overworld y Nether sin perder FPS.",
            "Ermöglicht nahtloses Better Grass in Vanilla und Sodium durch leichte JSON-Modelle für Overworld und Nether.",
            "Traz o visual Fast Better Grass para Vanilla e Sodium cobrindo Overworld e Nylium do Nether.",
            "Offre l'effetto Fast Better Grass in Vanilla e Sodium coprendo Overworld e Nether Nylium.",
        ),
        "features": _d(
            ["100 % compatible tout pack placé dessous", "Overworld : Grass, Podzol, Mycélium, Path, Farmland", "Nether : Crimson & Warped Nylium", "Zero perte de FPS sur Vanilla & Sodium"],
            ["Inherits any pack placed below", "Overworld: Grass, Podzol, Mycelium, Path & Farmland", "Nether: Crimson & Warped Nylium", "Zero FPS loss on Vanilla & Sodium"],
            ["Hereda packs debajo", "Cubre Overworld y Nether", "Máximos FPS", "Vanilla y Sodium"],
            ["Kombinierbar mit jedem Pack", "Overworld + Nether Nylium", "Volle FPS", "Vanilla & Sodium"],
            ["Combina com qualquer pack", "Overworld + Nylium do Nether", "Sem queda de FPS", "Vanilla e Sodium"],
            ["Eredita i pack sottostanti", "Overworld + Nether Nylium", "Zero calo FPS", "Vanilla e Sodium"],
        ),
        "cmds": ["Place HyperBetterGrass ABOVE your main resource pack"],
        "table": (
            ["Block", "Top & Sides", "Bottom"],
            [
                ["Grass Block", "grass_block_top (biome tinted)", "Dirt"],
                ["Snowy Grass / Podzol / Mycelium", "Top texture extended down sides", "Dirt"],
                ["Dirt Path & Farmland (Dry / Moist)", "Top texture extended (15 px height preserved)", "Dirt"],
                ["Crimson & Warped Nylium", "Nylium top texture extended down sides", "Netherrack"],
            ],
        ),
    },
    {
        "id": "HyperFullbright+", "name": "HyperFullbright+", "slug": "hyperfullbright", "repo": "HyperFullbright",
        "icon_file": "hyperfullbright.png",
        "type": "texture", "edition": "java", "vmin": 8, "vmax": 10, "cat": "utility",
        "desc": _d(
            "Éclaire les grottes sombres et détoure chaque minerai pour miner sans effort (1.21.2+).",
            "Make mining effortless! Light up the dark and outline every ore so you can spot them from a distance (1.21.2+).",
            "Ilumina cuevas oscuras y resalta cada mineral para minar sin esfuerzo (1.21.2+).",
            "Erhellt dunkle Höhlen und umrandet jedes Erz für müheloses Mining (1.21.2+).",
            "Ilumina cavernas escuras e destaca cada minério para minerar com facilidade (1.21.2+).",
            "Illumina le grotte buie ed evidenzia ogni minerale per scavare senza sforzo (1.21.2+).",
        ),
        "long_desc": _d(
            "HyperFullbright+ transforme votre monde Minecraft en un environnement clair et lumineux sans mod requis : vision de plein jour dans les grottes, minerais détourés, menus lisibles et compatibilité totale Vanilla, OptiFine, Fabric, Iris, Sodium et Lunar (1.21.2 et plus récent).",
            "HyperFullbright+ transforms your Minecraft world into a bright and clear environment with no mods required: daylight-like cave vision, outlined ores, readable UI/fonts, and full compatibility with Vanilla, OptiFine, Fabric, Iris, Sodium, and Lunar across 1.21.2+.",
            "Transforma tu mundo en un entorno luminoso sin mods: visión diurna en cuevas y minerales con bordes claros en 1.21.2+.",
            "Macht Höhlen taghell ganz ohne Mods: klare Erzumrisse, lesbare Menüs und kompatibel mit Vanilla, Sodium, OptiFine und Iris ab 1.21.2+.",
            "Transforma cavernas escuras em ambientes claros sem mods, com minérios destacados em 1.21.2+.",
            "Rende ogni grotta luminosa senza mod con minerali evidenziati e piena compatibilità 1.21.2+.",
        ),
        "features": _d(
            ["Minerais détourés haute visibilité", "Vision pleine lumière sans mod (Vanilla 1.21.2+)", "Compatible OptiFine, Sodium, Iris, Fabric & Lunar", "Menus et polices parfaitement lisibles"],
            ["Every valuable ore outlined", "Daylight-like cave vision (Vanilla 1.21.2+)", "Works with OptiFine, Fabric, Iris, Sodium & Lunar", "Clean readable UI and fonts"],
            ["Minerales con contorno", "Visión diurna sin mods (1.21.2+)", "Compatible Sodium, Iris y OptiFine", "Interfaz clara"],
            ["Klare Erzumrisse", "Taghelle Höhlen ohne Mods (1.21.2+)", "OptiFine, Sodium, Iris & Lunar", "Saubere Menüs"],
            ["Minérios contornados", "Visão clara sem mods (1.21.2+)", "Compatível Sodium, Iris e OptiFine", "Interface legível"],
            ["Minerali evidenziati", "Visione chiara senza mod (1.21.2+)", "Compatibile Sodium, Iris e OptiFine", "Interfaccia leggibile"],
        ),
        "cmds": ["Options → Resource Packs → Activate HyperFullbright+ (1.21.2+)"],
    },
]

PLUGINS = [
    {
        "id": "pReport", "name": "pReport", "slug": "preport", "icon_file": "periport.png",
        "type": "plugin", "edition": "java", "vmin": 0, "vmax": 10, "cat": "utility",
        "desc": _d(
            "Suite complète de signalements, sanctions (Warn/Mute/Ban), casier judiciaire et bot Discord JDA (1.8 – 26.2+).",
            "Ultra-optimized cross-version report suite featuring player sanctions, interactive GUIs, criminal history & Discord JDA sync (1.8 – 26.2+).",
            "Sistema optimizado de reportes, sanciones, historial y bot de Discord JDA (1.8 – 26.2+).",
            "Hochoptimierte Report-, Sanktions-, Strafregister- und Discord-JDA-Suite für 1.8 – 26.2+.",
            "Suite completa de denúncias, sanções, histórico e bot Discord JDA (1.8 – 26.2+).",
            "Suite completa per segnalazioni, sanzioni, storico e bot Discord JDA (1.8 – 26.2+).",
        ),
        "long_desc": _d(
            "pReport offre une gestion complète des signalements joueurs/bugs, sanctions (Warn/Mute/Ban) avec écran de ban personnalisable, filtre anti-insultes, GUIs interactives, base SQLite/MySQL (HikariCP) et synchronisation bidirectionnelle avec un bot Discord JDA 5.0 (logs de chat .txt, avatars 3D, slash commands) sur Spigot, Paper, Purpur, Leaf et Folia de la 1.8 à la 26.2+.",
            "pReport provides complete control over player & bug reports, automated Warn/Mute/Ban sanctions, criminal history GUI (/preport history), forbidden-word auto-warn filters, HikariCP SQLite/MySQL storage, PlaceholderAPI support, and two-way Discord JDA bot synchronization across Spigot, Paper, Purpur, Leaf, and Folia from 1.8 through 26.2+.",
            "Control completo de reportes, sanciones, historial en GUI, filtro automático de chat y sincronización con Discord JDA en Spigot/Paper/Folia.",
            "Vollständiges Report- & Sanktionssystem mit GUI, Schimpfwortfilter, SQLite/MySQL und Discord-JDA-Bot für Spigot, Paper, Purpur, Leaf & Folia.",
            "Controle completo de reports, sanções, histórico, filtro de palavras e bot Discord JDA.",
            "Gestione completa di segnalazioni, sanzioni, storico GUI, filtro chat e bot Discord JDA.",
        ),
        "features": _d(
            ["Support 1.8 – 26.2+ (Spigot, Paper, Purpur, Folia, Leaf)", "Workflow Claim-First & rapports clôturés immuables", "Bot Discord JDA bidirectionnel + logs chat .txt", "Casier joueur (/preport history), SQLite/MySQL & PlaceholderAPI"],
            ["Cross-version 1.8 – 26.2+ (Spigot, Paper, Purpur, Folia, Leaf)", "Claim-First & immutable closed reports workflow", "Two-way Discord JDA bot + chat_logs .txt", "Criminal history GUI, SQLite/MySQL & PlaceholderAPI"],
            ["Compatible 1.8 – 26.2+", "Bot Discord JDA", "Historial y filtro automático", "SQLite/MySQL & PlaceholderAPI"],
            ["1.8 – 26.2+ kompatibel", "Discord JDA Bot", "Strafregister-GUI", "SQLite/MySQL & PlaceholderAPI"],
            ["Compatível 1.8 – 26.2+", "Bot Discord JDA", "Histórico em GUI", "SQLite/MySQL & PlaceholderAPI"],
            ["Compatibile 1.8 – 26.2+", "Bot Discord JDA", "Storico in GUI", "SQLite/MySQL & PlaceholderAPI"],
        ),
        "cmds": ["/report <user|bug> <reason>", "/preport", "/preport history <player>", "/preport warn|mute|ban <player>", "/preport reload"],
    },
    {
        "id": "pTabs", "name": "pTabs", "slug": "ptabs", "icon_file": "ptab.png",
        "type": "plugin", "edition": "java", "vmin": 0, "vmax": 10, "cat": "utility",
        "desc": _d(
            "Tablist animée 80 slots, Scoreboard sans clignotement, BossBars individuelles, ActionBar et MOTD avec support Folia & Bedrock.",
            "All-in-one display suite: smooth animated tablists, flicker-free scoreboards, per-player bossbars, actionbars & native Folia/Bedrock support.",
            "Tablist animada de 80 slots, scoreboard sin parpadeo, bossbars y soporte Folia/Bedrock.",
            "Animierte 80-Slot-Tablist, flimmerfreies Scoreboard, BossBars, ActionBars & Folia/Bedrock.",
            "Tablist animada 80 slots, scoreboard, bossbars individuais e suporte Folia/Bedrock.",
            "Tablist animata 80 slot, scoreboard, bossbar individuali e supporto Folia/Bedrock.",
        ),
        "long_desc": _d(
            "pTabs gère tout l'affichage serveur de la 1.8 à la 26.2+ (Spigot, Paper, Purpur, Folia, Leaf) : animations inline 20 FPS (<animate gradient...>), 80 slots de Tablist avec tri par poids (weight.<number>), Scoreboards multi-conditions sans numéros rouges (Paper NumberFormat), BossBars 100 % individuelles, détection Bedrock/Geyser et importateur automatique depuis TAB (/ptabs import all).",
            "pTabs handles all server display elements from 1.8 through 26.2+ on Spigot, Paper, Purpur, Folia, and Leaf: smooth 20FPS inline color/gradient animations, 80-slot custom tablist layouts sorted by weight, flicker-free conditional scoreboards, per-player BossBars, Floodgate/Geyser Bedrock integration, and a 1-command TAB config importer (/ptabs import all).",
            "Suite completa de visualización con animaciones 20FPS, tablist 80 slots, soporte Bedrock e importador de TAB.",
            "Komplette Display-Suite mit 20FPS-Animationen, 80-Slot-Tablist, Floodgate-Bedrock-Support & TAB-Importer.",
            "Suite visual completa com animações 20FPS, suporte Bedrock e importador de configurações TAB.",
            "Suite grafica completa con animazioni 20FPS, supporto Bedrock e importatore TAB.",
        ),
        "features": _d(
            ["Tablist 80 slots & animations 20 FPS", "Scoreboard sans clignotement + masquage des numéros", "BossBars individuelles, ActionBar, MOTD & Welcome", "Importateur TAB (/ptabs import all) + Folia & Bedrock"],
            ["80-slot Tablist & 20FPS inline animations", "Flicker-free Scoreboard + blank numbers", "Per-player BossBars, ActionBar, MOTD & Welcome", "TAB importer (/ptabs import all) + Folia & Bedrock"],
            ["Tablist 80 slots y animaciones 20FPS", "Scoreboard sin parpadeo", "BossBars individuales y MOTD", "Importador TAB + Folia/Bedrock"],
            ["80-Slot-Tablist & 20FPS-Animationen", "Flimmerfreies Scoreboard", "Individuelle BossBars", "TAB-Importer + Folia/Bedrock"],
            ["Tablist 80 slots e animações", "Scoreboard sem flicker", "BossBars individuais", "Importador TAB + Folia/Bedrock"],
            ["Tablist 80 slot e animazioni", "Scoreboard fluido", "BossBar individuali", "Importatore TAB + Folia/Bedrock"],
        ),
        "cmds": ["/ptabs", "/ptabs import all", "/ptabs toggle <tb|sb|bs> [player]", "/ptabs reload"],
    },
    {
        "id": "pCPS", "name": "pCPS", "slug": "pcps", "icon_file": "pcps.png",
        "type": "plugin", "edition": "java", "vmin": 0, "vmax": 10, "cat": "combat",
        "desc": _d(
            "Limiteur de CPS fair-play avec BossBars fluides, plafonnement strict, multiplicateurs de clics et Top 10 (1.8 – 26.2+).",
            "Fair-play CPS limitation plugin with smooth BossBars, hard click rate capping, contextual limits, click multipliers & Top 10 leaderboards.",
            "Limitador de CPS justo con BossBars fluidas, límites contextuales y Top 10.",
            "Fairplay-CPS-Limiter mit BossBars, Kontextlimits, Multiplikatoren und Top-10-Rangliste.",
            "Limitador de CPS justo com BossBars, limites contextuais e ranking Top 10.",
            "Limitatore CPS fair-play con BossBar, limiti contestuali e classifica Top 10.",
        ),
        "long_desc": _d(
            "pCPS garantit le fair-play de la 1.8 à la 26.2+ sur Spigot, Paper, Purpur, Folia et Leaf : contrôle séparé clic gauche/droit, BossBars temps réel, limites contextuelles (sneak, eau, pose de blocs), multiplicateurs Double-CPS, Top 10 en GUI 54 slots, webhooks Discord avec avatars 3D et intégration PlaceholderAPI.",
            "pCPS enforces fair click limits from 1.8 through 26.2+ on Spigot, Paper, Purpur, Folia, and Leaf: separate Left/Right CPS capping with burst allowance, real-time smooth BossBars, contextual overrides (sneaking, water, block placing), Double-CPS bonus multipliers, 54-slot Top 10 Leaderboard GUI, Discord Webhooks, and PlaceholderAPI.",
            "Control preciso de CPS izquierdo y derecho con BossBars, multiplicadores, Top 10 y webhooks Discord.",
            "Präzises Links-/Rechtsklick-Limit mit BossBars, Double-CPS-Boni, Top-10-GUI und Discord-Webhooks.",
            "Controle separado de CPS esquerdo/direito com BossBars, bônus e ranking Top 10.",
            "Controllo preciso CPS sinistro/destro con BossBar, bonus, Top 10 e webhook Discord.",
        ),
        "features": _d(
            ["Plafond CPS gauche/droit + tolérance de burst", "Limites contextuelles (sneak, eau, pose de blocs)", "Classement Top 10 en GUI 54 slots & Double-CPS", "BossBars fluides, Webhooks Discord & PlaceholderAPI"],
            ["Hard Left/Right CPS cap + burst allowance", "Contextual overrides (sneak, water, placing)", "54-slot Top 10 GUI & Double-CPS multipliers", "Smooth BossBars, Discord Webhooks & PlaceholderAPI"],
            ["Límite estricto izquierda/derecha", "Límites contextuales", "Top 10 GUI y Double-CPS", "Discord Webhooks y PAPI"],
            ["Links/Rechts CPS-Limit", "Kontext-Regeln", "Top-10-GUI & Double-CPS", "Discord-Webhooks & PAPI"],
            ["Limite esquerdo/direito", "Regras contextuais", "Ranking Top 10 e bônus", "Discord Webhooks e PAPI"],
            ["Limite sinistro/destro", "Regole contestuali", "Classifica Top 10 e bonus", "Discord Webhook e PAPI"],
        ),
        "cmds": ["/cps", "/pcps", "/pcps leaderboard <LEFT|RIGHT|TOTAL>", "/pcps add-double-cps <player> <mult> <LEFT|RIGHT|BOTH>", "/pcps reload"],
    },
    {
        "id": "pThrone", "name": "pThrone", "slug": "pthrone", "icon_file": "pthrone.png",
        "type": "plugin", "edition": "java", "vmin": 0, "vmax": 10, "cat": "combat",
        "desc": _d(
            "Plugin King of the Hill (KOTH) & conquête de Trône avec récompenses, 28 niveaux, affichages 3D et BossBars (1.8 – 26.2+).",
            "King of the Hill & Throne Conquest plugin with configurable rewards, 28-level progression, 3D displays, team bonuses & anti-AFK.",
            "Plugin KOTH y conquista de tronos con recompensas, 28 niveles, displays 3D y anti-AFK.",
            "KOTH- & Thron-Eroberungs-Plugin mit 28 Leveln, 3D-Displays, Team-Boni und Anti-AFK.",
            "Plugin KOTH e conquista de trono com recompensas, 28 níveis, displays 3D e anti-AFK.",
            "Plugin KOTH e conquista del trono con ricompense, 28 livelli, display 3D e anti-AFK.",
        ),
        "long_desc": _d(
            "pThrone anime vos Warzones, Factions, Towny ou Survie : un seul joueur (ou équipe) peut occuper le trône pour remporter des récompenses progressives sur 28 niveaux, avec affichages 3D modernes (1.19.4+) ou ArmorStand (1.8–1.12), éditeur GUI (/pthrone), items flottants, BossBars, anti-AFK et compatibilité Vault/PlaceholderAPI.",
            "pThrone brings Warzone, Factions, Towny, and Survival servers to life: capture and hold Thrones for configurable rewards, climb a 28-level progression system, use modern 3D Display Entities (1.19.4+) with legacy ArmorStand fallback (1.8–1.12), edit everything via /pthrone GUI, plus Team/Faction speedups, BossBars, and Anti-AFK.",
            "Anima tu Warzone con tronos capturables, 28 niveles de progresión, editor GUI y soporte Vault/PAPI.",
            "Bringt Action in Warzones: 28 Level, Ingame-GUI-Editor (/pthrone), 3D-Displays und Anti-AFK.",
            "Movimenta sua Warzone com tronos capturáveis, 28 níveis, editor GUI e suporte Vault/PAPI.",
            "Anima la tua Warzone con troni conquistabili, 28 livelli, editor GUI e supporto Vault/PAPI.",
        ),
        "features": _d(
            ["Capture de trône KOTH solo ou en équipe", "Progression sur 28 niveaux & récompenses YML", "Affichages 3D (1.19.4+) & fallback ArmorStand (1.8+)", "Éditeur GUI (/pthrone), BossBars & Anti-AFK"],
            ["Solo or Team/Faction Throne conquest", "28-level progression & per-throne YML config", "3D Display Entities (1.19.4+) & ArmorStand (1.8+)", "GUI Editor (/pthrone), BossBars & Anti-AFK"],
            ["Conquista KOTH solo o en equipo", "Progresión de 28 niveles", "Displays 3D y ArmorStand", "Editor GUI y Anti-AFK"],
            ["Solo- oder Team-Eroberung", "28-Level-Fortschritt", "3D-Displays & ArmorStand", "GUI-Editor & Anti-AFK"],
            ["Conquista solo ou em equipe", "Sistema de 28 níveis", "Displays 3D e ArmorStand", "Editor GUI e Anti-AFK"],
            ["Conquista solo o in team", "Sistema a 28 livelli", "Display 3D e ArmorStand", "Editor GUI e Anti-AFK"],
        ),
        "cmds": ["/pthrone", "/pthrone level", "/pthrone create <name>", "/pthrone set pos1|pos2 <name>", "/pthrone reload"],
    },
]

# Base CSS — NO grid background, NO hero bloat, subtle clean animations, green-on-hover card buttons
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
  transition: background-color 0.22s ease, color 0.22s ease;
}
a { color: inherit; text-decoration: none; }
.container { max-width: 1320px; margin: 0 auto; padding: 0 24px; }

/* Subtle entrance animations */
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes popMenu {
  from { opacity: 0; transform: translateY(-6px) scale(0.97); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}

/* SaaS Left Sidebar + Mobile Topbar */
.saas-sidebar {
  position: fixed; top: 0; left: 0; bottom: 0; width: 248px; z-index: 80;
  background: var(--header-bg); border-right: 1px solid var(--border);
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 22px 16px; gap: 18px; overflow-y: auto;
  transition: transform 0.22s ease;
}
.sidebar-top { display: flex; flex-direction: column; gap: 16px; }
.brand {
  display: flex; align-items: baseline; gap: 8px;
  font-weight: 900; font-size: 1.32rem; letter-spacing: 0.09em; text-transform: uppercase;
  padding: 2px 6px;
}
.brand-sub { font-size: 0.72rem; font-weight: 700; color: var(--mc-green-hi); letter-spacing: 0.04em; text-transform: none; }
.header-search-form {
  display: flex; align-items: center;
  background: var(--surface-2); border: 1px solid var(--border); border-radius: 8px;
  padding: 0 10px; height: 38px; width: 100%;
  transition: border-color 0.15s ease;
}
.header-search-form:focus-within { border-color: var(--mc-green-hi); }
.header-search-form svg { width: 15px; height: 15px; color: var(--muted); flex-shrink: 0; margin-right: 8px; }
.header-search-input {
  width: 100%; border: none; background: transparent; color: var(--text);
  font-size: 0.86rem; font-weight: 600; outline: none; padding: 0;
}
.header-search-input::placeholder { color: var(--muted); }
.nav-links { display: flex; flex-direction: column; gap: 4px; }
.nav-link {
  display: flex; align-items: center; gap: 10px;
  padding: 10px 12px; border-radius: 8px; font-weight: 700; font-size: 0.9rem; color: var(--muted);
  white-space: nowrap; transition: background 0.14s ease, color 0.14s ease;
}
.nav-link svg { width: 16px; height: 16px; flex-shrink: 0; }
.nav-link:hover { background: var(--surface-2); color: var(--text); }
.sidebar-bottom {
  display: flex; flex-direction: column; gap: 4px;
  padding-top: 14px; border-top: 1px solid var(--border);
}
.mobile-topbar {
  display: none; position: sticky; top: 0; z-index: 75;
  background: var(--header-bg); border-bottom: 1px solid var(--border);
  padding: 10px 16px; align-items: center; justify-content: space-between;
}
.burger-btn {
  display: inline-flex; align-items: center; justify-content: center;
  width: 38px; height: 38px; border-radius: 8px;
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  cursor: pointer; font-size: 1.2rem; line-height: 1;
}
.burger-btn:hover { border-color: var(--mc-green-hi); color: var(--mc-green-hi); }
.app-shell {
  margin-left: 248px; min-height: 100vh; display: flex; flex-direction: column;
}
.app-shell > main, .app-shell > #pack-detail-root { flex: 1; }

/* Primary / Secondary Buttons */
.mc-btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 11px 20px; font-weight: 800; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.04em;
  background: var(--mc-green); color: #ffffff;
  border-top: 2px solid var(--mc-green-hi);
  border-left: 2px solid var(--mc-green-hi);
  border-right: 2px solid var(--mc-green-lo);
  border-bottom: 3px solid var(--mc-green-lo);
  border-radius: 6px; cursor: pointer;
  transition: transform 0.14s ease, background 0.16s ease;
}
.mc-btn:hover { background: #479b2f; transform: translateY(-1px); }
.mc-btn-secondary {
  background: var(--surface-2); color: var(--text);
  border: 1px solid var(--border); border-bottom: 3px solid var(--border);
}
.mc-btn-secondary:hover { background: var(--border); }

/* Neutral Card Download Button -> turns Green ONLY on hover */
.card-dl-btn {
  display: inline-flex; align-items: center; justify-content: center; width: 100%;
  padding: 10px 14px; font-weight: 800; font-size: 0.86rem; text-transform: uppercase; letter-spacing: 0.04em;
  background: var(--surface-2); color: var(--text);
  border: 1px solid var(--border); border-bottom: 3px solid var(--border);
  border-radius: 6px; cursor: pointer;
  transition: background 0.18s ease, color 0.18s ease, border-color 0.18s ease, transform 0.14s ease;
}
.card:hover .card-dl-btn, .card-dl-btn:hover, .carousel-card:hover .card-dl-btn {
  background: var(--mc-green); color: #ffffff;
  border-color: var(--mc-green-hi); border-bottom-color: var(--mc-green-lo);
}

/* Spacious Matte Hero (NO grid, NO AI box) */
.hero {
  background-color: var(--hero-bg);
  border-bottom: 1px solid var(--border);
  padding: 88px 0 76px;
  animation: fadeUp 0.38s ease both;
}
.hero h1 {
  font-size: clamp(2.1rem, 4.5vw, 3.4rem);
  margin: 0 0 16px; line-height: 1.08; font-weight: 900; max-width: 820px;
}
.hero p { max-width: 680px; color: var(--muted); font-size: 1.12rem; margin: 0 0 30px; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 12px; }

/* Search Bar + Filter Drawer + Dual Version Range Slider */
.section { padding: 64px 0; }
.section-head { margin-bottom: 26px; }
.section-head h2 { margin: 0 0 6px; font-size: 1.75rem; font-weight: 800; }
.section-head p { margin: 0; color: var(--muted); }

.search-panel-wrap { margin-bottom: 28px; }
.controls-row { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
.search-input-wrap { position: relative; flex: 1; min-width: 240px; }
.search-input-wrap svg {
  position: absolute; left: 14px; top: 50%; transform: translateY(-50%);
  width: 17px; height: 17px; color: var(--muted); pointer-events: none;
}
.search-input {
  width: 100%; background: var(--surface); color: var(--text);
  border: 1px solid var(--border); border-radius: 9px;
  padding: 13px 16px 13px 42px; font-size: 1rem;
}
.search-input:focus { outline: 2px solid var(--mc-green-hi); border-color: transparent; }

.btn-filter-toggle {
  display: inline-flex; align-items: center; gap: 8px;
  background: var(--surface); color: var(--text); border: 1px solid var(--border);
  border-radius: 9px; padding: 12px 18px; font-weight: 700; font-size: 0.94rem; cursor: pointer;
  transition: border-color 0.15s ease, color 0.15s ease;
}
.btn-filter-toggle svg { width: 16px; height: 16px; }
.btn-filter-toggle:hover, .btn-filter-toggle.open { border-color: var(--mc-green-hi); color: var(--mc-green-hi); }

.filter-drawer {
  display: none; margin-top: 12px;
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 20px; animation: popMenu 0.18s ease both;
}
.filter-drawer.open { display: block; }
.filter-groups { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px; }
.filter-group-title {
  font-size: 0.78rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--muted); margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center;
}
.filter-pills { display: flex; flex-wrap: wrap; gap: 7px; }
.pill {
  display: inline-flex; align-items: center; gap: 6px;
  background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
  border-radius: 7px; padding: 7px 11px; font-weight: 700; font-size: 0.84rem; cursor: pointer;
  transition: background 0.14s ease, color 0.14s ease, border-color 0.14s ease;
}
.pill svg { width: 14px; height: 14px; flex-shrink: 0; }
.pill:hover { color: var(--text); border-color: var(--muted); }
.pill.active { background: var(--mc-green); border-color: var(--mc-green-hi); color: #ffffff; }

/* Dual-Handle Version Range Slider */
.range-box { padding: 8px 2px 4px; }
.range-readout { font-size: 0.9rem; font-weight: 800; color: var(--mc-green-hi); margin-bottom: 12px; }
.dual-slider { position: relative; height: 28px; display: flex; align-items: center; }
.dual-track {
  position: absolute; left: 0; right: 0; height: 6px; border-radius: 999px;
  background: var(--surface-2); border: 1px solid var(--border);
}
.dual-fill {
  position: absolute; height: 6px; border-radius: 999px; background: var(--mc-green-hi);
}
.dual-slider input[type="range"] {
  position: absolute; left: 0; width: 100%; margin: 0; background: none;
  pointer-events: none; -webkit-appearance: none; appearance: none; height: 28px;
}
.dual-slider input[type="range"]::-webkit-slider-thumb {
  pointer-events: auto; -webkit-appearance: none; appearance: none;
  width: 18px; height: 18px; border-radius: 50%;
  background: #ffffff; border: 3px solid var(--mc-green); cursor: pointer;
  box-shadow: 0 2px 6px rgba(0,0,0,0.35);
}
.dual-slider input[type="range"]::-moz-range-thumb {
  pointer-events: auto; width: 18px; height: 18px; border-radius: 50%;
  background: #ffffff; border: 3px solid var(--mc-green); cursor: pointer;
}
.range-ticks {
  display: flex; justify-content: space-between; font-size: 0.72rem; color: var(--muted); margin-top: 6px;
}

/* Cards Grid */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap: 24px; }
.card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 24px; display: flex; flex-direction: column; gap: 16px;
  transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
  animation: fadeUp 0.35s ease both;
}
.card:hover { transform: translateY(-3px); border-color: var(--mc-green-hi); box-shadow: 0 10px 24px rgba(0,0,0,0.18); }
.card-head { display: flex; align-items: center; gap: 14px; }
.card-head img { width: 58px; height: 58px; border-radius: 10px; flex-shrink: 0; }
.card-head h3 { margin: 0; font-size: 1.14rem; font-weight: 800; }
.badge-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }
.tag-chip { font-size: 0.72rem; font-weight: 700; padding: 2px 8px; border-radius: 5px; background: var(--badge-bg); color: var(--muted); }
.card p { margin: 0; color: var(--muted); font-size: 0.93rem; flex: 1; }
.empty-state {
  display: none; text-align: center; padding: 36px 20px;
  background: var(--surface); border: 1px dashed var(--border); border-radius: 10px;
  color: var(--muted); font-weight: 600;
}

/* Split Download Button with Mirror Icons & Pop Animation */
.split-dl { position: relative; display: inline-flex; align-items: stretch; }
.split-main { border-top-right-radius: 0; border-bottom-right-radius: 0; }
.split-arrow {
  border-top-left-radius: 0; border-bottom-left-radius: 0;
  border-left: 1px solid rgba(255,255,255,0.22);
  padding: 11px 14px; transition: transform 0.15s ease;
}
.split-arrow[aria-expanded="true"] span { transform: rotate(180deg); display: inline-block; }
.split-menu {
  display: none; position: absolute; right: 0; top: calc(100% + 6px); z-index: 200;
  min-width: 225px; background: var(--surface); border: 1px solid var(--border);
  border-radius: 9px; padding: 4px; box-shadow: 0 14px 30px rgba(0,0,0,0.34);
  animation: popMenu 0.16s ease both;
}
.split-menu.open { display: flex; flex-direction: column; gap: 2px; }
.split-menu a {
  display: flex; align-items: center; gap: 8px;
  padding: 8px 10px; border-radius: 6px; font-size: 0.87rem; font-weight: 700;
  transition: background 0.12s ease, color 0.12s ease;
}
.split-menu a svg { width: 17px; height: 17px; flex-shrink: 0; }
.split-menu a:hover { background: var(--surface-2); color: var(--mc-green-hi); }

/* Product Page */
.pack-hero {
  position: relative; z-index: 35;
  padding: 40px 0; border-bottom: 1px solid var(--border); background: var(--hero-bg); animation: fadeUp 0.3s ease both;
}
.pack-hero-inner { display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap; }
.pack-title-row { display: flex; align-items: center; gap: 22px; }
.pack-title-row img { width: 92px; height: 92px; border-radius: 14px; flex-shrink: 0; }
.pack-title-row h1 { margin: 0; font-size: clamp(1.7rem, 3.2vw, 2.5rem); font-weight: 900; }
.pack-tagline { margin: 6px 0 0; color: var(--muted); font-size: 1rem; max-width: 650px; }
.pack-cta-right { display: flex; flex-direction: column; align-items: flex-end; gap: 8px; }

.detail-grid { display: grid; grid-template-columns: 2.25fr 1fr; gap: 28px; margin-top: 34px; align-items: start; }
@media (min-width: 861px) {
  .detail-grid aside { position: sticky; top: 84px; }
}
.panel { background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 30px; margin-bottom: 24px; }
.panel h2 { margin-top: 0; font-size: 1.28rem; font-weight: 800; border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-bottom: 16px; }
.readme-body h2 { margin-top: 22px; font-size: 1.18rem; border-bottom: 1px solid var(--border); padding-bottom: 6px; }
.readme-body h3 { margin-top: 18px; font-size: 1.04rem; }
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
.mini-mob-icon {
  width: 22px; height: 22px; border-radius: 4px; vertical-align: middle;
  margin-right: 8px; image-rendering: pixelated; border: 1px solid var(--border);
}
.bug-btn-row { margin-top: 20px; display: flex; justify-content: flex-start; }
.craft-overview-img { width: 100%; border-radius: 8px; margin: 18px 0; background: transparent; }
.craft-inline-img { width: 100%; max-width: 290px; border-radius: 6px; border: 1px solid var(--border); margin: 8px 0 14px; display: block; }
.info-kv { display: flex; justify-content: space-between; gap: 12px; padding: 9px 0; border-bottom: 1px solid var(--border); font-size: 0.9rem; }
.info-kv:last-child { border-bottom: none; }
.info-k { color: var(--muted); font-weight: 600; }
.info-v { font-weight: 700; text-align: right; }

/* Rich Footer (Icon-Only Socials, Cyclable Theme Icon, Language Select) */
.site-footer {
  border-top: 1px solid var(--border);
  background: var(--surface);
  padding: 36px 0 28px;
  color: var(--muted);
  margin-top: 56px;
}
.footer-top {
  display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap;
  padding-bottom: 22px; border-bottom: 1px solid var(--border);
}
.footer-author h3 { margin: 0 0 6px; color: var(--text); font-size: 1.12rem; font-weight: 900; }
.footer-author p { margin: 0; font-size: 0.92rem; max-width: 520px; }
.social-links { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
.social-icon-btn {
  display: inline-flex; align-items: center; justify-content: center;
  width: 40px; height: 40px; border-radius: 9px;
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  transition: transform 0.14s ease, border-color 0.14s ease, color 0.14s ease;
}
.social-icon-btn svg { width: 19px; height: 19px; }
.social-icon-btn:hover { transform: translateY(-2px); border-color: var(--mc-green-hi); color: var(--mc-green-hi); }

.footer-bottom {
  display: flex; align-items: center; justify-content: space-between;
  gap: 16px; flex-wrap: wrap; padding-top: 18px; font-size: 0.86rem;
}
.footer-controls { display: flex; align-items: center; gap: 10px; }
.theme-cycle-btn {
  display: inline-flex; align-items: center; justify-content: center;
  width: 38px; height: 38px; border-radius: 8px;
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border); cursor: pointer;
  transition: border-color 0.14s ease, color 0.14s ease;
}
.theme-cycle-btn:hover { border-color: var(--mc-green-hi); color: var(--mc-green-hi); }
.theme-cycle-btn svg { width: 18px; height: 18px; }
.ctrl-select {
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 8px; padding: 8px 12px; font-weight: 600; font-size: 0.86rem; cursor: pointer;
}

/* Real Back Button & Info Bug Button */
.back-btn {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 8px 14px; border-radius: 8px; margin-bottom: 16px;
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  font-weight: 700; font-size: 0.88rem; cursor: pointer;
  transition: border-color 0.15s ease, color 0.15s ease, transform 0.14s ease;
}
.back-btn svg { width: 15px; height: 15px; }
.back-btn:hover { border-color: var(--mc-green-hi); color: var(--mc-green-hi); transform: translateX(-2px); }

.info-bug-btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 7px;
  width: 100%; margin-top: 14px; padding: 9px 12px; border-radius: 7px;
  background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
  font-weight: 700; font-size: 0.84rem; transition: border-color 0.15s ease, color 0.15s ease;
}
.info-bug-btn svg { width: 14px; height: 14px; }
.info-bug-btn:hover { border-color: #f59e0b; color: #f59e0b; }

/* HyperFonts Download Modal */
.hf-modal-backdrop {
  position: fixed; inset: 0; z-index: 200;
  background: rgba(0,0,0,0.68); backdrop-filter: blur(4px);
  display: none; align-items: center; justify-content: center; padding: 16px;
}
.hf-modal-backdrop.open { display: flex; }
.hf-modal {
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
  max-width: 680px; width: 100%; max-height: 85vh; overflow-y: auto;
  padding: 24px; box-shadow: 0 20px 50px rgba(0,0,0,0.5); animation: popMenu 0.16s ease both;
}
.hf-modal-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 8px; }
.hf-modal-head h3 { margin: 0; font-size: 1.25rem; font-weight: 900; }
.hf-modal-close {
  width: 34px; height: 34px; border-radius: 8px; border: 1px solid var(--border);
  background: var(--surface-2); color: var(--text); font-size: 1.1rem; cursor: pointer;
}
.hf-font-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 10px; margin-top: 16px; }
.hf-font-item {
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  background: var(--surface-2); border: 1px solid var(--border); border-radius: 9px;
  padding: 12px 14px; transition: border-color 0.14s ease, transform 0.14s ease;
}
.hf-font-item:hover { border-color: var(--mc-green-hi); transform: translateY(-1px); }
.hf-font-name { font-weight: 800; font-size: 0.94rem; }
.hf-font-preview { font-size: 1.05rem; color: var(--text); margin: 3px 0; }
.hf-font-base { font-size: 0.76rem; color: var(--muted); }
.hf-font-dl {
  padding: 6px 11px; border-radius: 6px; background: var(--mc-green); color: #fff;
  font-size: 0.78rem; font-weight: 800; text-transform: uppercase; flex-shrink: 0;
}

/* Random Featured Carousel Banner (Slow Smooth Marquee + Edge Fades + Big Sober Cards) */
@keyframes carouselMarquee {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); }
}
.carousel-section {
  border-bottom: 1px solid var(--border);
  background: var(--surface);
  padding: 44px 0 50px;
  overflow: hidden;
}
.carousel-header {
  display: flex; flex-direction: column; gap: 6px; margin-bottom: 24px;
}
.carousel-header h2 { margin: 0; font-size: 1.6rem; font-weight: 900; letter-spacing: 0.01em; }
.carousel-header p { margin: 0; color: var(--muted); font-size: 1rem; }
.carousel-viewport { overflow: hidden; width: 100%; position: relative; padding: 6px 0; }
.carousel-viewport::before,
.carousel-viewport::after {
  content: ""; position: absolute; top: 0; bottom: 0; width: 100px; z-index: 4; pointer-events: none;
}
.carousel-viewport::before { left: 0; background: linear-gradient(to right, var(--surface) 0%, transparent 100%); }
.carousel-viewport::after { right: 0; background: linear-gradient(to left, var(--surface) 0%, transparent 100%); }
.carousel-track {
  display: flex; gap: 24px; width: max-content; will-change: transform;
  animation: carouselMarquee 135s linear infinite;
}
.carousel-viewport:hover .carousel-track { animation-play-state: paused; }
.carousel-card {
  flex: 0 0 500px; min-height: 205px; border: 1px solid var(--border);
  border-radius: 12px; padding: 26px 28px; display: flex; align-items: center; gap: 22px;
  background: var(--surface-2);
  transition: border-color 0.16s ease, transform 0.16s ease, box-shadow 0.16s ease;
}
.carousel-card:hover { border-color: var(--mc-green-hi); transform: translateY(-3px); box-shadow: 0 12px 28px rgba(0,0,0,0.18); }
.carousel-card img { width: 116px; height: 116px; border-radius: 14px; flex-shrink: 0; }
.carousel-card-meta { min-width: 0; flex: 1; display: flex; flex-direction: column; gap: 9px; }
.carousel-card-title { font-weight: 900; font-size: 1.24rem; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.carousel-card-sub {
  font-size: 0.94rem; color: var(--muted); line-height: 1.5;
  display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
}
.carousel-card-tags { display: flex; flex-wrap: wrap; gap: 6px; }
.carousel-card-badge {
  display: inline-block; font-size: 0.74rem; font-weight: 700;
  padding: 3px 9px; border-radius: 5px; background: var(--badge-bg); color: var(--text);
}
.carousel-card-badge.accent { color: var(--mc-green-hi); }
.carousel-card .card-dl-btn { margin-top: 4px; }

/* Bug Report Questionnaire */
.bug-form {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 24px; max-width: 720px; display: flex; flex-direction: column; gap: 16px;
}
.bug-field { display: flex; flex-direction: column; gap: 6px; }
.bug-field label { font-size: 0.86rem; font-weight: 800; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
.bug-input, .bug-select, .bug-textarea {
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 8px; padding: 10px 12px; font-size: 0.95rem; font-family: inherit;
}
.bug-textarea { min-height: 130px; resize: vertical; }
.bug-input:focus, .bug-select:focus, .bug-textarea:focus { outline: 2px solid var(--mc-green-hi); border-color: transparent; }

@media (max-width: 980px) {
  .saas-sidebar { transform: translateX(-100%); box-shadow: 8px 0 32px rgba(0,0,0,0.35); }
  .saas-sidebar.open { transform: translateX(0); }
  .mobile-topbar { display: flex; }
  .app-shell { margin-left: 0; }
}
@media (max-width: 860px) {
  .detail-grid { grid-template-columns: 1fr; }
  .pack-cta-right { align-items: flex-start; }
  .split-menu { left: 0; right: auto; }
}
@media (max-width: 580px) {
  .container { padding: 0 16px; }
  .carousel-card { flex: 0 0 340px; padding: 18px; gap: 16px; min-height: 170px; }
  .carousel-card img { width: 84px; height: 84px; }
  .carousel-viewport::before, .carousel-viewport::after { width: 42px; }
  .hero { padding: 48px 0 42px; }
  .grid { grid-template-columns: 1fr; }
  .pack-title-row { flex-direction: column; align-items: flex-start; gap: 14px; }
  .split-dl, .split-main { width: 100%; }
}
"""


def _build_localized_readme_html(item: dict, lang: str) -> str:
    t = UI_I18N[lang]
    pid = item["id"]
    is_tex = item["type"] == "texture"
    is_plug = item["type"] == "plugin"
    desc = item["long_desc"][lang]
    feats = "".join(f"<li>{html.escape(f)}</li>" for f in item["features"][lang])
    cmds = "".join(f"<li><code class='inline-code'>{html.escape(c)}</code></li>" for c in item["cmds"])
    steps = (
        t.get("plugin_install_steps", t["install_steps"])
        if is_plug
        else (t["tex_install_steps"] if is_tex else t["install_steps"])
    )
    install_li = "".join(f"<li>{html.escape(s)}</li>" for s in steps)

    def _cell_with_icon(cell: str, row_idx: int) -> str:
        esc = html.escape(cell)
        if pid == "ExtraMobHeads" and row_idx >= 0:
            icon_map = [
                "zombie", "blaze", "mooshroom", "ghast", "ender_dragon",
            ]
            if row_idx < len(icon_map):
                return f'<img src="../assets/mobs/{icon_map[row_idx]}.png" class="mini-mob-icon" alt="">{esc}'
        elif pid == "ExtraMobEggDrops" and row_idx >= 0:
            icon_map = ["egg_passive", "egg_hostile", "egg_rare"]
            if row_idx < len(icon_map):
                return f'<img src="../assets/mobs/{icon_map[row_idx]}.png" class="mini-mob-icon" alt="">{esc}'
        return esc

    table_html = ""
    if "table" in item:
        headers, rows = item["table"]
        th = "".join(f"<th>{html.escape(h)}</th>" for h in headers)
        tb = "".join(
            "<tr>"
            + "".join(
                f"<td>{_cell_with_icon(c, idx) if ci == 0 else html.escape(c)}</td>"
                for ci, c in enumerate(r)
            )
            + "</tr>"
            for idx, r in enumerate(rows)
        )
        table_html = f'<div class="table-scroll"><table class="mc-table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'

    compat_table = ""
    min_ver = VERSION_STOPS[item["vmin"]]
    if is_plug:
        compat_table = f"""
        <div class="table-scroll"><table class="mc-table">
          <thead><tr><th>Platform</th><th>Minecraft Java</th></tr></thead>
          <tbody>
            <tr><td><code class="inline-code">Spigot / Paper / Purpur / Folia / Leaf (.jar)</code></td><td>{min_ver} – 26.2+</td></tr>
          </tbody>
        </table></div>"""
    elif is_tex:
        if item["vmin"] >= 6:
            compat_table = f"""
        <div class="table-scroll"><table class="mc-table">
          <thead><tr><th>Archive</th><th>Minecraft Java</th></tr></thead>
          <tbody>
            <tr><td><code class="inline-code">{pid}-{min_ver}+.zip</code></td><td>{min_ver} – 26.2+</td></tr>
          </tbody>
        </table></div>"""
        else:
            compat_table = f"""
        <div class="table-scroll"><table class="mc-table">
          <thead><tr><th>Archive</th><th>Minecraft Java</th></tr></thead>
          <tbody>
            <tr><td><code class="inline-code">{pid}-Modern-1.20.2+.zip</code></td><td>1.20.2 – 26.2+</td></tr>
            <tr><td><code class="inline-code">{pid}-1.13-1.20.1.zip</code></td><td>1.13 – 1.20.1</td></tr>
            <tr><td><code class="inline-code">{pid}-Legacy-1.8-1.12.2.zip</code></td><td>1.8 – 1.12.2</td></tr>
          </tbody>
        </table></div>"""
    elif item["vmin"] >= 6:
        compat_table = f"""
        <div class="table-scroll"><table class="mc-table">
          <thead><tr><th>Archive</th><th>Minecraft Java</th></tr></thead>
          <tbody>
            <tr><td><code class="inline-code">{pid}-Modern-{min_ver}+.zip</code></td><td>{min_ver} – 26.2+</td></tr>
          </tbody>
        </table></div>"""
    else:
        compat_table = f"""
        <div class="table-scroll"><table class="mc-table">
          <thead><tr><th>Archive</th><th>Minecraft Java</th></tr></thead>
          <tbody>
            <tr><td><code class="inline-code">{pid}-Modern-1.20.2+.zip</code></td><td>1.20.2 – 26.2+</td></tr>
            <tr><td><code class="inline-code">{pid}-{min_ver}-1.20.1.zip</code></td><td>{min_ver} – 1.20.1</td></tr>
          </tbody>
        </table></div>"""

    extra_media = ""
    if pid == "ExtraCraftRecipes":
        extra_media = """
        <img src="../assets/crafts/crafts_overview.png" alt="Recipes Overview" class="craft-overview-img">
        <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(185px,1fr));gap:10px;margin:14px 0;">
          <img src="../assets/crafts/elytra.png" alt="Elytra" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/trident.png" alt="Trident" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/totem_of_undying.png" alt="Totem" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/enchanted_golden_apple.png" alt="God Apple" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/spawner.png" alt="Spawner" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/budding_amethyst.png" alt="Budding Amethyst" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/reinforced_deepslate.png" alt="Reinforced Deepslate" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/saddle.png" alt="Saddle" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/name_tag.png" alt="Name Tag" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/bell.png" alt="Bell" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/cobweb.png" alt="Cobweb" class="craft-inline-img" style="margin:0;">
          <img src="../assets/crafts/music_disc_cat.png" alt="Music Discs" class="craft-inline-img" style="margin:0;">
        </div>"""
    else:
        pack_img_dir = ROOT / "assets" / "packs" / pid
        if pack_img_dir.exists():
            imgs = sorted(pack_img_dir.glob("*.png"))
            extra_media = "".join(
                f'<img src="../assets/packs/{pid}/{img.name}" alt="{pid} visual" class="craft-overview-img">'
                for img in imgs
            )
        if not extra_media and "extra_img" in item:
            extra_media = f'<img src="{item["extra_img"]}" alt="{pid} preview" class="craft-overview-img">'

    if pid == "ExtraMobHeads":
        mob_rows = [
            ("ender_dragon", "Ender Dragon", "Dragon Head", "100%", "100%", "100%", "100%"),
            ("wither", "Wither", "Wither Head", "100%", "100%", "100%", "100%"),
            ("ghast", "Ghast / Iron Golem / Guardian", "Mob Head", "20%", "25%", "30%", "35%"),
            ("mooshroom", "Mooshroom / Ocelot / Villager / Witch", "Mob Head", "15%", "19%", "23%", "27%"),
            ("blaze", "Blaze / Enderman / Cave Spider / Magma Cube / Wither Skeleton / Piglin", "Head / Skull", "12%", "15%", "18%", "21%"),
            ("zombie", "Zombie / Skeleton / Creeper / Cow / Pig / Sheep / Chicken / Spider / Squid / Slime", "Head / Skull", "10%", "13%", "16%", "19%"),
        ]
        m_tb = "".join(
            f'<tr><td><img src="../assets/mobs/{ico}.png" class="mini-mob-icon" alt="">{html.escape(mob)}</td>'
            + "".join(f"<td>{html.escape(c)}</td>" for c in rest)
            + "</tr>"
            for ico, mob, *rest in mob_rows
        )
        table_html += (
            '<div class="table-scroll" style="margin-top:14px;"><table class="mc-table">'
            "<thead><tr><th>Mob</th><th>Head Item</th><th>Base</th><th>Looting I</th><th>Looting II</th><th>Looting III</th></tr></thead>"
            f"<tbody>{m_tb}</tbody></table></div>"
        )

    return f"""
    <p>{html.escape(desc)}</p>
    <h2>{html.escape(t['md_features'])}</h2>
    <ul>{feats}</ul>
    {extra_media}
    {table_html}
    <h2>{html.escape(t['md_commands'])}</h2>
    <ul>{cmds}</ul>
    <h2>{html.escape(t['md_compat'])}</h2>
    {compat_table}
    <h2>{html.escape(t['md_install'])}</h2>
    <ol>{install_li}</ol>
    """


def _catalog_items() -> list[dict]:
    items = []
    for item in PACKS + TEXTURES + PLUGINS:
        t_kind = item["type"]
        if t_kind == "texture":
            url = f"./textures/{item['slug']}.html"
        elif t_kind == "plugin":
            url = f"./plugins/{item['slug']}.html"
        else:
            url = f"./packs/{item['id'].lower()}.html"
        icon_file = item.get("icon_file", f"{item['id']}.png")
        search_txt = " ".join(
            [item["id"], item["type"], item["edition"], item["cat"]]
            + [item["desc"][l] for l in LANGS]
            + [item["long_desc"][l] for l in LANGS]
        )
        items.append({
            "id": item["id"],
            "name": item.get("name", item["id"]),
            "type": item["type"],
            "edition": item["edition"],
            "vmin": item["vmin"],
            "vmax": item["vmax"],
            "cat": item["cat"],
            "icon": icon_file,
            "url": url,
            "desc": item["desc"],
            "search": search_txt,
        })
    return items


def build_data_js() -> str:
    readmes = {}
    for item in PACKS + TEXTURES + PLUGINS:
        readmes[item["id"]] = {lang: _build_localized_readme_html(item, lang) for lang in LANGS}
    payload = {
        "ui": UI_I18N,
        "versions": VERSION_STOPS,
        "packs": PACKS,
        "textures": TEXTURES,
        "plugins": PLUGINS,
        "catalog": _catalog_items(),
        "readmes": readmes,
    }
    return f"window.EXTRASURVIVAL_DATA = {json.dumps(payload, ensure_ascii=False)};"


APP_JS = r"""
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
"""


def render_header(prefix: str) -> str:
    return f"""
<header class="mobile-topbar">
  <a href="{prefix}index.html" class="brand" style="padding:0;">MCTOOL <span class="brand-sub">Pinou007</span></a>
  <button id="burger-btn" type="button" class="burger-btn" aria-label="Menu" aria-expanded="false">☰</button>
</header>
<aside id="saas-sidebar" class="saas-sidebar" aria-label="Navigation">
  <div class="sidebar-top">
    <a href="{prefix}index.html" class="brand">MCTOOL <span class="brand-sub">Pinou007</span></a>
    <form class="header-search-form" action="{prefix}search.html" method="get" role="search">
      {SVGS['search']}
      <input class="header-search-input" type="search" name="q" data-i18n-placeholder="nav_search" placeholder="Search..." aria-label="Search">
    </form>
    <nav class="nav-links" aria-label="Categories">
      <a class="nav-link" href="{prefix}index.html">{SVGS['all']}<span data-i18n="nav_home">Home</span></a>
      <a class="nav-link" href="{prefix}search.html?type=datapack">{SVGS['datapack']}<span data-i18n="nav_datapacks">Datapacks</span></a>
      <a class="nav-link" href="{prefix}search.html?type=texture">{SVGS['texture']}<span data-i18n="nav_textures">Texture Packs</span></a>
      <a class="nav-link" href="{prefix}search.html?type=plugin">{SVGS['plugin']}<span data-i18n="nav_plugins">Plugins</span></a>
      <a class="nav-link" href="{prefix}search.html?type=mod">{SVGS['mod']}<span data-i18n="nav_mods">Mods</span></a>
      <a class="nav-link" href="{prefix}search.html?type=addon">{SVGS['addon']}<span data-i18n="nav_addons">Addons</span></a>
    </nav>
  </div>
  <div class="sidebar-bottom">
    <a class="nav-link" href="{prefix}bug-report.html">{SVGS['bug']}<span data-i18n="nav_bug">Report a Bug</span></a>
    <a class="nav-link" href="https://pinou007.fr" target="_blank" rel="noopener noreferrer">{SVGS['globe']}<span>pinou007.fr</span></a>
  </div>
</aside>
<div class="app-shell">"""


def render_footer(prefix: str = "./") -> str:
    socials = [
        ("pinou007.fr", "https://pinou007.fr", SVGS["globe"]),
        ("Instagram", "https://www.instagram.com/pinou007/", SVGS["instagram"]),
        ("TikTok", "https://www.tiktok.com/@pinou007yt", SVGS["tiktok"]),
        ("Discord (@pinou007)", "https://discord.gg/Y3w3tBsqE6", SVGS["discord"]),
        ("YouTube", "https://www.youtube.com/@pinou007", SVGS["youtube"]),
        ("GitHub", "https://github.com/Pinou007", SVGS["github"]),
        ("contact@pinou007.fr", "mailto:contact@pinou007.fr", SVGS["email"]),
    ]
    social_html = "".join(
        f'<a class="social-icon-btn" href="{url}" target="_blank" rel="noopener noreferrer" title="{label}" aria-label="{label}">{icon}</a>'
        for label, url, icon in socials
    )
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-author">
        <h3>MCTool — Pinou007</h3>
        <p data-i18n="author_bio">Creator of Minecraft datapacks, resource packs, and custom survival tools.</p>
      </div>
      <div class="social-links">
        {social_html}
      </div>
    </div>
    <div class="footer-bottom">
      <p data-i18n="footer_note" style="margin:0;">MCTool • Created by Pinou007 for Minecraft. Not affiliated with Mojang or Microsoft.</p>
      <div class="footer-controls">
        <a href="https://pinou007.fr" target="_blank" rel="noopener noreferrer" class="nav-link" style="padding:6px 10px;">{SVGS['globe']}<span>pinou007.fr</span></a>
        <a href="{prefix}bug-report.html" class="nav-link" style="padding:6px 10px;">{SVGS['bug']}<span data-i18n="nav_bug">Report a Bug</span></a>
        <a href="{prefix}legal.html" class="nav-link" style="padding:6px 10px;" data-i18n="nav_legal">Terms &amp; Legal</a>
        <button id="theme-cycle" type="button" class="theme-cycle-btn" aria-label="Theme"></button>
        <select id="lang-select" class="ctrl-select" aria-label="Language">
          <option value="fr">Français</option>
          <option value="en">English</option>
          <option value="es">Español</option>
          <option value="de">Deutsch</option>
          <option value="pt">Português</option>
          <option value="it">Italiano</option>
        </select>
      </div>
    </div>
  </div>
</footer>
</div>"""


def render_filter_controls(drawer_open_default: bool = False) -> str:
    open_cls = " open" if drawer_open_default else ""
    ticks = "".join(f"<span>{v}</span>" for v in VERSION_STOPS)
    return f"""
    <div class="search-panel-wrap">
      <div class="controls-row">
        <div class="search-input-wrap">
          {SVGS['search']}
          <input id="pack-search" class="search-input" type="search" data-i18n-placeholder="search_placeholder" placeholder="Search a pack, block, feature, or keyword..." aria-label="Search">
        </div>
        <button id="filter-toggle" type="button" class="btn-filter-toggle{open_cls}">
          {SVGS['filter']}<span data-i18n="filter_btn">Filters</span><span>▾</span>
        </button>
      </div>
      <div id="filter-drawer" class="filter-drawer{open_cls}">
        <div class="filter-groups">
          <div>
            <div class="filter-group-title" data-i18n="filter_type_label">Type</div>
            <div class="filter-pills">
              <button type="button" class="pill active" data-type-filter="all">{SVGS['all']}<span data-i18n="type_all">All</span></button>
              <button type="button" class="pill" data-type-filter="datapack">{SVGS['datapack']}<span data-i18n="type_datapack">Datapacks</span></button>
              <button type="button" class="pill" data-type-filter="texture">{SVGS['texture']}<span data-i18n="type_texture">Texture Packs</span></button>
              <button type="button" class="pill" data-type-filter="plugin">{SVGS['plugin']}<span data-i18n="type_plugin">Plugins</span></button>
              <button type="button" class="pill" data-type-filter="mod">{SVGS['mod']}<span data-i18n="type_mod">Mods</span></button>
              <button type="button" class="pill" data-type-filter="addon">{SVGS['addon']}<span data-i18n="type_addon">Addons</span></button>
            </div>
          </div>

          <div>
            <div class="filter-group-title" data-i18n="filter_ed_label">Edition</div>
            <div class="filter-pills">
              <button type="button" class="pill active" data-ed-filter="all" data-i18n="ed_all">All</button>
              <button type="button" class="pill" data-ed-filter="java" data-i18n="ed_java">Java Edition</button>
              <button type="button" class="pill" data-ed-filter="bedrock" data-i18n="ed_bedrock">Bedrock Edition</button>
            </div>
          </div>

          <div>
            <div class="filter-group-title">
              <span data-i18n="filter_ver_label">Version Range</span>
              <span id="ver-readout" class="range-readout" style="margin:0;">1.8 — 26.2+</span>
            </div>
            <div class="range-box">
              <div class="dual-slider">
                <div class="dual-track"></div>
                <div id="ver-fill" class="dual-fill" style="left:0%;width:100%;"></div>
                <input id="ver-min" type="range" min="0" max="{len(VERSION_STOPS)-1}" value="0" aria-label="Minimum version">
                <input id="ver-max" type="range" min="0" max="{len(VERSION_STOPS)-1}" value="{len(VERSION_STOPS)-1}" aria-label="Maximum version">
              </div>
              <div class="range-ticks">{ticks}</div>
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
    ver_label = f"{VERSION_STOPS[c['vmin']]} – {VERSION_STOPS[c['vmax']]}"
    fmt_tag = "Plugin" if c["type"] == "plugin" else ("Resource Pack" if c["type"] == "texture" else "Datapack")
    return f"""
    <article class="card filterable-card" data-type="{c['type']}" data-edition="{c['edition']}" data-vmin="{c['vmin']}" data-vmax="{c['vmax']}" data-cat="{c['cat']}" data-search="{html.escape(c['search'])}">
      <div class="card-head">
        <img src="./assets/icons/{c['icon']}" alt="{html.escape(c['name'])}">
        <div>
          <h3><a href="{c['url']}">{html.escape(c['name'])}</a></h3>
          <div class="badge-row">
            <span class="tag-chip">{fmt_tag}</span>
            <span class="tag-chip">{ver_label}</span>
          </div>
        </div>
      </div>
      <p data-item-desc="{c['id']}">{html.escape(c['desc']['en'])}</p>
      <a class="card-dl-btn" href="{c['url']}" data-i18n="btn_card_download">Download</a>
    </article>"""


def build_index_html() -> str:
    catalog = _catalog_items()
    dp_cards = "".join(render_card(c) for c in catalog if c["type"] == "datapack")
    tx_cards = "".join(render_card(c) for c in catalog if c["type"] == "texture")
    pl_cards = "".join(render_card(c) for c in catalog if c["type"] == "plugin")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>MCTool by Pinou007 — Minecraft Datapacks, Resource Packs &amp; Plugins</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
{render_header("./")}
<main>
  <section class="hero">
    <div class="container">
      <h1 data-i18n="hero_title">UPGRADE YOUR MINECRAFT SURVIVAL</h1>
      <p data-i18n="hero_sub">Modular datapacks, crisp resource packs, and lightweight utilities crafted for solo and multiplayer survival.</p>
      <div class="hero-actions">
        <a href="#datapacks" class="mc-btn" data-i18n="hero_cta">Browse Datapacks</a>
        <a href="#textures" class="mc-btn mc-btn-secondary" data-i18n="hero_textures">Texture Packs</a>
        <a href="./search.html" class="mc-btn mc-btn-secondary" data-i18n="hero_all">Explore All</a>
      </div>
    </div>
  </section>

  <section class="carousel-section" aria-label="Featured">
    <div class="container">
      <div class="carousel-header">
        <h2 data-i18n="carousel_title">Discover &amp; Featured</h2>
        <p data-i18n="carousel_sub">Explore a randomized showcase of ExtraSurvival datapacks, resource packs &amp; plugins.</p>
      </div>
      <div class="carousel-viewport">
        <div id="featured-carousel-track" class="carousel-track"></div>
      </div>
    </div>
  </section>

  <section id="datapacks" class="section container" data-section-grid>
    <div class="section-head">
      <h2 data-i18n="dp_title">Minecraft Datapacks</h2>
      <p data-i18n="dp_sub">Clean, configurable survival packs with automatic overlays supporting 1.16 to 26.2+.</p>
    </div>
    {render_filter_controls(drawer_open_default=False)}
    <div class="grid">{dp_cards}</div>
    <div class="empty-state" data-i18n="no_results" style="margin-top:16px;">No content found matching these filters.</div>
  </section>

  <section id="textures" class="section container" data-section-grid>
    <div class="section-head">
      <h2 data-i18n="textures_title">Hyper Texture Packs</h2>
      <p data-i18n="textures_sub">High-visibility resource packs and crisp HD custom fonts.</p>
    </div>
    <div class="grid">{tx_cards}</div>
    <div class="empty-state" data-i18n="no_results" style="margin-top:16px;">No content found matching these filters.</div>
  </section>

  <section id="plugins" class="section container" data-section-grid>
    <div class="section-head">
      <h2 data-i18n="plugins_title">Bukkit / Paper / Folia Plugins</h2>
      <p data-i18n="plugins_sub">Ultra-optimized server plugins for Spigot, Paper, Purpur, Folia &amp; Leaf (1.8 – 26.2+).</p>
    </div>
    <div class="grid">{pl_cards}</div>
    <div class="empty-state" data-i18n="no_results" style="margin-top:16px;">No content found matching these filters.</div>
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
  <title>Search — MCTool</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
{render_header("./")}
<main class="section container">
  <a href="./index.html" class="back-btn" onclick="if(history.length>1){{history.back();return false;}}">{SVGS['back']}<span data-i18n="btn_back">Back</span></a>
  <div class="section-head" style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:12px;">
    <div>
      <h1 style="margin:0 0 6px;font-size:2rem;font-weight:900;" data-i18n="search_title">Search &amp; Filters</h1>
      <p data-i18n="search_sub" style="margin:0;color:var(--muted);">Filter by format, edition, version range, and category.</p>
    </div>
    <div style="font-weight:800;color:var(--muted);"><span id="results-num">{len(catalog)}</span> <span data-i18n="results_count">results</span></div>
  </div>
  {render_filter_controls(drawer_open_default=True)}
  <div class="grid">{all_cards}</div>
  <div id="global-empty" class="empty-state" data-i18n="no_results" style="margin-top:16px;">No content found matching these filters.</div>
</main>
{render_footer()}
<script src="./data.js"></script>
<script src="./app.js"></script>
</body>
</html>"""


def _build_product_page(item: dict, kind: str) -> str:
    from urllib.parse import quote
    is_tex = kind == "texture"
    is_plug = kind == "plugin"
    slug_cf = item["slug"] if (is_tex or is_plug) else item["id"].lower()
    if is_plug:
        cf_url = f"https://www.curseforge.com/minecraft/bukkit-plugins/{slug_cf}"
        mr_url = f"https://modrinth.com/plugin/{slug_cf}"
        gh_url = "https://github.com/Pinou007"
        install_h_key = "plugin_install_h"
        fmt_label = "Plugin (.jar)"
        bug_type_param = "Plugin"
    elif is_tex:
        cf_url = f"https://www.curseforge.com/minecraft/texture-packs/{slug_cf}"
        mr_url = f"https://modrinth.com/resourcepack/{slug_cf}"
        gh_url = f"https://github.com/Pinou007/{item['repo']}/releases/latest"
        install_h_key = "tex_install_h"
        fmt_label = "Resource Pack (.zip)"
        bug_type_param = "Resource Pack"
    else:
        cf_url = f"https://www.curseforge.com/minecraft/data-packs/{slug_cf}"
        mr_url = f"https://modrinth.com/datapack/{slug_cf}"
        gh_url = "https://github.com/Pinou007/ExtraSurvival/releases/latest"
        install_h_key = "install_h"
        fmt_label = "Datapack (.zip)"
        bug_type_param = "Datapack"

    title = item.get("name", item["id"])
    icon_file = item.get("icon_file", f"{item['id']}.png")
    ver_label = f"{VERSION_STOPS[item['vmin']]} – {VERSION_STOPS[item['vmax']]}"
    cmds_html = "".join(f'<code class="cmd-code">{html.escape(c)}</code>' for c in item["cmds"])
    feat_html = "".join(f"<li>{html.escape(f)}</li>" for f in item["features"]["en"])
    readme_default = _build_localized_readme_html(item, "en")
    bug_href = f"../bug-report.html?pack={quote(title)}&type={quote(bug_type_param)}"

    hf_modal_html = ""
    hf_fonts_css = ""
    if item["id"] == "HyperFonts":
        hf_fonts_css = '\n  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Arimo:wght@500&family=Caveat:wght@600&family=Cinzel:wght@600&family=Fredoka:wght@500&family=Montserrat:wght@500&family=Orbitron:wght@600&family=Oxanium:wght@600&family=Patrick+Hand&family=Pixelify+Sans:wght@500&family=Playfair+Display:wght@500&family=Roboto:wght@500&family=Space+Grotesk:wght@500&display=swap">'
        split_download = """
    <button type="button" class="mc-btn" data-hf-trigger="1" data-i18n="btn_choose_font">Choose Font</button>"""
        hf_packs = [
            ("MinecraftHD", "Pixelify Sans", "Stefie Justprince (SIL OFL 1.1)", "'Pixelify Sans', sans-serif"),
            ("Fantasy", "Cinzel", "Natanael Gama / Ndiscovered (SIL OFL 1.1)", "'Cinzel', serif"),
            ("Brush", "Caveat", "Pablo Impallari & Cyreal (SIL OFL 1.1)", "'Caveat', cursive"),
            ("Montserrat", "Montserrat", "Julieta Ulanovsky / ZkySky (SIL OFL 1.1)", "'Montserrat', sans-serif"),
            ("Serif", "Playfair Display", "Claus Eggers Sørensen (SIL OFL 1.1)", "'Playfair Display', serif"),
            ("PvP", "Oxanium", "Severin Meyer (SIL OFL 1.1)", "'Oxanium', sans-serif"),
            ("CyberHUD", "Orbitron", "Matt McInerney (SIL OFL 1.1)", "'Orbitron', sans-serif"),
            ("Roboto", "Roboto", "Christian Robertson / Google Fonts (Apache 2.0)", "'Roboto', sans-serif"),
            ("Arial", "Arimo", "Steve Matteson / Google Fonts (Apache 2.0)", "'Arimo', sans-serif"),
            ("Handwriting", "Patrick Hand", "Patrick Wagesreiter (SIL OFL 1.1)", "'Patrick Hand', cursive"),
            ("Rounded", "Fredoka", "Milena Brandao / Hafonton (SIL OFL 1.1)", "'Fredoka', sans-serif"),
            ("SpaceTech", "Space Grotesk", "Florian Karsten (SIL OFL 1.1)", "'Space Grotesk', sans-serif"),
        ]
        hf_items = "".join(
            f'<div class="hf-font-item">'
            f'<div><div class="hf-font-name">{html.escape(n)}</div>'
            f'<div class="hf-font-preview" style="font-family:{ff};">Minecraft 123 — Abc</div>'
            f'<div class="hf-font-base">{html.escape(base)} — {html.escape(cred)}</div></div>'
            f'<a href="../downloads/hyperfonts/HyperFonts-{n}.zip" download class="hf-font-dl">Download</a></div>'
            for n, base, cred, ff in hf_packs
        )
        hf_modal_html = f"""
<div id="hf-modal" class="hf-modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="hf-modal-h">
  <div class="hf-modal">
    <div class="hf-modal-head">
      <h3 id="hf-modal-h" data-i18n="hf_modal_title">Choose Your HyperFonts Style</h3>
      <button id="hf-modal-close" type="button" class="hf-modal-close" aria-label="Close">✕</button>
    </div>
    <p data-i18n="hf_modal_sub" style="margin:0;color:var(--muted);font-size:0.92rem;">Preview each smoothed font live and download its .zip pack directly:</p>
    <div class="hf-font-grid">{hf_items}</div>
  </div>
</div>"""
    else:
        split_download = f"""
    <div class="split-dl" data-split-dl>
      <a href="{cf_url}" target="_blank" rel="noopener noreferrer" class="mc-btn split-main" data-i18n="btn_download_cf">Download on CurseForge</a>
      <button type="button" class="mc-btn split-arrow" aria-haspopup="true" aria-expanded="false" aria-label="More platforms"><span>▾</span></button>
      <div class="split-menu" role="menu">
        <a href="{cf_url}" target="_blank" rel="noopener noreferrer" role="menuitem">{SVGS['curseforge']}<span data-i18n="opt_curseforge">Download on CurseForge</span></a>
        <a href="{mr_url}" target="_blank" rel="noopener noreferrer" role="menuitem">{SVGS['modrinth']}<span data-i18n="opt_modrinth">Download on Modrinth</span></a>
        <a href="{gh_url}" target="_blank" rel="noopener noreferrer" role="menuitem">{SVGS['github']}<span data-i18n="opt_github">Download on GitHub</span></a>
      </div>
    </div>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — MCTool</title>
  <link rel="stylesheet" href="../styles.css">{hf_fonts_css}
</head>
<body>
{render_header("../")}
<div id="pack-detail-root" data-pack-id="{item['id']}" data-pack-kind="{kind}">
  <section class="pack-hero">
    <div class="container">
      <a href="../index.html" class="back-btn" onclick="if(history.length>1){{history.back();return false;}}">{SVGS['back']}<span data-i18n="btn_back">Back</span></a>
      <div class="pack-hero-inner">
        <div class="pack-title-row">
          <img src="../assets/icons/{icon_file}" alt="{title}">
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
        <div id="detail-readme" class="readme-body">
          {readme_default}
        </div>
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
        <div class="info-kv"><span class="info-k" data-i18n="compat_label">Versions</span><span class="info-v">Java {ver_label}</span></div>
        <div class="info-kv"><span class="info-k" data-i18n="category_label">Category</span><span class="info-v">{item['cat'].capitalize()}</span></div>
        <a href="{bug_href}" class="info-bug-btn">{SVGS['bug']}<span data-i18n="btn_report_pack">Report a bug for this pack</span></a>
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
{hf_modal_html}
{render_footer("../")}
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


def build_bug_report_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Report a Bug — MCTool</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
{render_header("./")}
<main class="section container">
  <a href="./index.html" class="back-btn" onclick="if(history.length>1){{history.back();return false;}}">{SVGS['back']}<span data-i18n="btn_back">Back</span></a>
  <div class="section-head">
    <h1 style="margin:0 0 6px;font-size:2rem;font-weight:900;" data-i18n="bug_title">Report a Bug</h1>
    <p data-i18n="bug_sub">Answer a few quick questions to open a pre-filled GitHub issue.</p>
  </div>
  <form id="bug-report-form" class="bug-form">
    <div class="bug-field">
      <label for="bug-type" data-i18n="bug_type">Content Type</label>
      <select id="bug-type" class="bug-select" required>
        <option value="Datapack">Datapack</option>
        <option value="Resource Pack">Resource Pack</option>
        <option value="Plugin">Plugin</option>
        <option value="Website">Website</option>
      </select>
    </div>
    <div class="bug-field">
      <label for="bug-item" data-i18n="bug_item">Affected Pack / Plugin</label>
      <input id="bug-item" class="bug-input" type="text" placeholder="e.g. HyperXray, ExtraMobHeads, pReport, ExtraSurvival Site..." required>
    </div>
    <div class="bug-field">
      <label for="bug-ver" data-i18n="bug_ver">Minecraft Version</label>
      <input id="bug-ver" class="bug-input" type="text" placeholder="e.g. 1.21.6, 1.20.1, 1.8.9" required>
    </div>
    <div class="bug-field">
      <label for="bug-env" data-i18n="bug_env">Environment</label>
      <select id="bug-env" class="bug-select" required>
        <option value="Singleplayer (Vanilla)">Singleplayer (Vanilla)</option>
        <option value="Dedicated Server (Vanilla)">Dedicated Server (Vanilla)</option>
        <option value="Paper / Purpur / Spigot / Folia">Paper / Purpur / Spigot / Folia</option>
        <option value="Fabric / Forge / NeoForge / Sodium">Fabric / Forge / NeoForge / Sodium</option>
      </select>
    </div>
    <div class="bug-field">
      <label for="bug-severity" data-i18n="bug_severity">Severity / Impact</label>
      <select id="bug-severity" class="bug-select" required>
        <option value="Normal (Gameplay bug / visual glitch)">Normal (Gameplay bug / visual glitch)</option>
        <option value="Minor (Typo / UI / suggestion)">Minor (Typo / UI / suggestion)</option>
        <option value="Major (Feature broken / crash / console error)">Major (Feature broken / crash / console error)</option>
      </select>
    </div>
    <div class="bug-field">
      <label for="bug-addons" data-i18n="bug_addons">Other packs / plugins / mods installed (optional)</label>
      <input id="bug-addons" class="bug-input" type="text" placeholder="e.g. Sodium 0.6, Iris, LuckPerms, PlaceholderAPI...">
    </div>
    <div class="bug-field">
      <label for="bug-summary" data-i18n="bug_summary">Short Summary</label>
      <input id="bug-summary" class="bug-input" type="text" placeholder="Short title of the bug" required>
    </div>
    <div class="bug-field">
      <label for="bug-desc" data-i18n="bug_desc">Steps to Reproduce &amp; Details</label>
      <textarea id="bug-desc" class="bug-textarea" placeholder="What happened? What did you expect?" required></textarea>
    </div>
    <div class="bug-field">
      <label for="bug-logs" data-i18n="bug_logs">Error message or console logs (optional)</label>
      <textarea id="bug-logs" class="bug-textarea" style="min-height:80px;" placeholder="Paste any error or console snippet here..."></textarea>
    </div>
    <div>
      <button type="submit" class="mc-btn" data-i18n="bug_submit">Open Bug Report on GitHub</button>
    </div>
  </form>
</main>
{render_footer()}
<script src="./data.js"></script>
<script src="./app.js"></script>
</body>
</html>"""


def build_legal_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Conditions Générales &amp; Mentions Légales — MCTool</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
{render_header("./")}
<main class="section container" style="max-width:860px;">
  <a href="./index.html" class="back-btn" onclick="if(history.length>1){{history.back();return false;}}">{SVGS['back']}<span data-i18n="btn_back">Back</span></a>
  <div class="panel readme-body">
    <h1>Conditions Générales d'Utilisation (CGU) &amp; Mentions Légales</h1>
    <p><em>Dernière mise à jour : 2026</em></p>

    <h2>1. Éditeur du site (Mentions Légales)</h2>
    <p>Le site <strong>ExtraSurvival</strong> est édité à titre personnel par <strong>Pinou007</strong>.<br>
    Contact : <a href="mailto:contact@pinou007.fr" style="color:var(--mc-green-hi);">contact@pinou007.fr</a> — Discord : <a href="https://discord.gg/Y3w3tBsqE6" target="_blank" rel="noopener noreferrer" style="color:var(--mc-green-hi);">discord.gg/Y3w3tBsqE6</a>.</p>
    <p><strong>Hébergement :</strong> Site statique hébergé via GitHub Pages (GitHub, Inc., 88 Colin P Kelly Jr St, San Francisco, CA 94107, USA).</p>

    <h2>2. Objet &amp; Conditions Générales d'Utilisation (CGU)</h2>
    <p>ExtraSurvival met gratuitement à disposition des datapacks, packs de textures et plugins Minecraft développés par Pinou007, ainsi que des liens de téléchargement vers CurseForge, Modrinth et GitHub.</p>
    <ul>
      <li>Les créations sont fournies « en l'état » sans garantie expresse ou implicite. Sauvegardez toujours vos mondes et serveurs avant d'installer un datapack ou un plugin.</li>
      <li>Vous êtes autorisé à utiliser les packs sur vos mondes solo et serveurs multijoueurs. La redistribution commerciale ou l'appropriation de la paternité sans autorisation est interdite.</li>
      <li>Les polices intégrées dans <strong>HyperFonts</strong> restent soumises à leurs licences libres respectives (SIL Open Font License 1.1 et Apache License 2.0), détaillées dans le fichier <code>CREDITS.txt</code> et sur la page dédiée.</li>
    </ul>

    <h2>3. Données personnelles &amp; Cookies</h2>
    <p>Ce site est entièrement statique et <strong>ne collecte aucune donnée personnelle</strong>, n'utilise aucun traceur publicitaire et ne dépose aucun cookie de suivi. Seules vos préférences d'affichage (langue et thème clair/sombre/système) sont enregistrées localement dans votre navigateur via <code>localStorage</code>.</p>

    <h2>4. Non-affiliation Mojang / Microsoft</h2>
    <p>ExtraSurvival n'est pas un produit officiel de Minecraft et n'est ni approuvé ni affilié à Mojang AB ou Microsoft Corporation.</p>

    <hr style="border:none;border-top:1px solid var(--border);margin:28px 0;">

    <h1>Terms of Use &amp; Legal Notice (EN)</h1>
    <p><strong>Publisher:</strong> Pinou007 (<a href="mailto:contact@pinou007.fr" style="color:var(--mc-green-hi);">contact@pinou007.fr</a>). Hosted on GitHub Pages.</p>
    <p>All datapacks, resource packs, and plugins are provided "as is" for personal and server use. Always back up your world before installation. This static website collects zero personal data and only stores your theme and language preferences locally in <code>localStorage</code>. Not an official Minecraft product; not approved by or associated with Mojang or Microsoft.</p>
  </div>
</main>
{render_footer("./")}
<script src="./data.js"></script>
<script src="./app.js"></script>
</body>
</html>"""


def build_404_html(is_root: bool = False) -> str:
    prefix = "/ExtraSurvival/site/" if is_root else "./"
    css_href = "/ExtraSurvival/site/styles.css" if is_root else "./styles.css"
    home_href = "/ExtraSurvival/site/index.html" if is_root else "./index.html"
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>404 — MCTool</title>
  <link rel="stylesheet" href="{css_href}">
  <style>
    .nf-wrap {{ max-width: 680px; margin: 56px auto; padding: 0 20px; text-align: center; }}
    .nf-card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 36px 28px; }}
    .nf-code {{ font-size: 3.2rem; font-weight: 900; color: var(--mc-green-hi); margin: 0 0 8px; line-height: 1; }}
    .nf-title {{ font-size: 1.55rem; font-weight: 800; margin: 0 0 10px; }}
    .nf-desc {{ color: var(--muted); margin: 0 0 24px; font-size: 1rem; }}
    .nf-actions {{ display: flex; justify-content: center; flex-wrap: wrap; gap: 12px; margin-bottom: 28px; }}
    .nf-game-box {{ border-top: 1px solid var(--border); padding-top: 22px; }}
    .nf-game-canvas {{
      width: 100%; max-width: 560px; height: 170px; background: var(--bg);
      border: 1px solid var(--border); border-radius: 8px; display: block; margin: 12px auto 8px; cursor: pointer;
    }}
  </style>
</head>
<body>
<div class="nf-wrap">
  <div class="nf-card">
    <p class="nf-code">404</p>
    <h1 id="nf-title" class="nf-title">Page introuvable</h1>
    <p id="nf-desc" class="nf-desc">Cette page n'existe pas ou a été déplacée.</p>
    <div id="nf-actions" class="nf-actions">
      <a id="nf-home" href="{home_href}" class="mc-btn">Retour à l'accueil</a>
    </div>
    <div class="nf-game-box">
      <div style="display:flex;justify-content:space-between;max-width:560px;margin:0 auto;font-size:0.86rem;font-weight:700;color:var(--muted);">
        <span>Block Jumper — Espace ou Clic pour sauter</span>
        <span>Score : <strong id="nf-score" style="color:var(--mc-green-hi);">0</strong></span>
      </div>
      <canvas id="nf-game" class="nf-game-canvas" width="560" height="170"></canvas>
    </div>
  </div>
</div>
<script>
(function() {{
  var p = (window.location.pathname || "").toLowerCase();
  var titleEl = document.getElementById("nf-title");
  var descEl = document.getElementById("nf-desc");
  var actEl = document.getElementById("nf-actions");
  var homeEl = document.getElementById("nf-home");
  if (window.location.hostname && window.location.hostname.indexOf("github.io") === -1 && window.location.protocol !== "file:") {{
    homeEl.href = "/site/index.html";
  }}
  var m = p.match(/\\/(packs|datapacks|textures|plugins|mods)\\/([a-z0-9_-]+)(?:\\.html)?$/);
  if (m) {{
    var kind = m[1];
    var slug = m[2];
    var cfClass = "data-packs";
    var label = "Pack introuvable";
    if (kind === "textures") {{ cfClass = "texture-packs"; label = "Pack de textures introuvable"; }}
    else if (kind === "plugins") {{ cfClass = "bukkit-plugins"; label = "Plugin introuvable"; }}
    else if (kind === "mods") {{ cfClass = "mc-mods"; label = "Mod introuvable"; }}
    titleEl.textContent = label + " (" + slug + ")";
    descEl.textContent = "Ce contenu n'est pas disponible ici ou a été retiré. Vous pouvez le consulter directement sur CurseForge.";
    var cfBtn = document.createElement("a");
    cfBtn.href = "https://www.curseforge.com/minecraft/" + cfClass + "/" + encodeURIComponent(slug);
    cfBtn.target = "_blank";
    cfBtn.rel = "noopener noreferrer";
    cfBtn.className = "mc-btn";
    cfBtn.textContent = "Voir sur CurseForge";
    actEl.insertBefore(cfBtn, homeEl);
    homeEl.className = "mc-btn mc-btn-secondary";
  }}

  // Minimalist Block Jumper Canvas mini-game (zero emojis)
  var cvs = document.getElementById("nf-game");
  var ctx = cvs.getContext("2d");
  var scoreEl = document.getElementById("nf-score");
  var py = 122, vy = 0, jumping = false, obs = [], score = 0, speed = 4.2, dead = false, tick = 0;
  function reset() {{ py = 122; vy = 0; jumping = false; obs = []; score = 0; speed = 4.2; dead = false; scoreEl.textContent = "0"; }}
  function jump() {{ if (dead) {{ reset(); return; }} if (!jumping) {{ vy = -10.5; jumping = true; }} }}
  document.addEventListener("keydown", function(e) {{ if (e.code === "Space" || e.code === "ArrowUp") {{ e.preventDefault(); jump(); }} }});
  cvs.addEventListener("pointerdown", jump);
  function loop() {{
    ctx.clearRect(0, 0, cvs.width, cvs.height);
    ctx.fillStyle = "#32363e";
    ctx.fillRect(0, 150, cvs.width, 2);
    if (!dead) {{
      tick++;
      vy += 0.56;
      py += vy;
      if (py >= 122) {{ py = 122; vy = 0; jumping = false; }}
      if (tick % 75 === 0) {{ obs.push({{ x: cvs.width, w: 22, h: 24 + (tick % 14) }}); }}
      for (var i = obs.length - 1; i >= 0; i--) {{
        obs[i].x -= speed;
        ctx.fillStyle = "#4b5563";
        ctx.fillRect(obs[i].x, 150 - obs[i].h, obs[i].w, obs[i].h);
        if (obs[i].x < 84 && obs[i].x + obs[i].w > 56 && py + 28 > 150 - obs[i].h) {{ dead = true; }}
        if (obs[i].x + obs[i].w < 0) {{ obs.splice(i, 1); score++; speed = Math.min(8.5, 4.2 + score * 0.12); scoreEl.textContent = String(score); }}
      }}
    }} else {{
      ctx.fillStyle = "#f0f2f5";
      ctx.font = "bold 15px sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("Game Over — Cliquez ou Espace pour rejouer", cvs.width / 2, 75);
    }}
    ctx.fillStyle = "#52a535";
    ctx.fillRect(56, py, 28, 28);
    requestAnimationFrame(loop);
  }}
  loop();
}})();
</script>
</body>
</html>"""


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / "packs").mkdir(parents=True, exist_ok=True)
    (ROOT / "textures").mkdir(parents=True, exist_ok=True)
    (ROOT / "plugins").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets").mkdir(parents=True, exist_ok=True)

    hf_prev = WS_ROOT / "HyperFonts" / "preview.png"
    if hf_prev.exists():
        shutil.copy2(hf_prev, ROOT / "assets" / "hyperfonts_preview.png")

    (ROOT / "styles.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (ROOT / "data.js").write_text(build_data_js() + "\n", encoding="utf-8")
    (ROOT / "app.js").write_text(APP_JS.strip() + "\n", encoding="utf-8")
    (ROOT / "index.html").write_text(build_index_html(), encoding="utf-8")
    (ROOT / "search.html").write_text(build_search_html(), encoding="utf-8")
    (ROOT / "bug-report.html").write_text(build_bug_report_html(), encoding="utf-8")
    (ROOT / "legal.html").write_text(build_legal_html(), encoding="utf-8")
    (ROOT / "404.html").write_text(build_404_html(is_root=False), encoding="utf-8")

    for p in PACKS:
        (ROOT / "packs" / f"{p['id'].lower()}.html").write_text(_build_product_page(p, "datapack"), encoding="utf-8")
    for t in TEXTURES:
        (ROOT / "textures" / f"{t['slug']}.html").write_text(_build_product_page(t, "texture"), encoding="utf-8")
    for pl in PLUGINS:
        (ROOT / "plugins" / f"{pl['slug']}.html").write_text(_build_product_page(pl, "plugin"), encoding="utf-8")

    (WS_ROOT / "index.html").write_text(REDIRECT_HTML + "\n", encoding="utf-8")
    (WS_ROOT / "404.html").write_text(build_404_html(is_root=True), encoding="utf-8")

    print(f"Generated site/index.html, site/search.html, site/bug-report.html, {len(PACKS)} pack pages, {len(TEXTURES)} texture pages, {len(PLUGINS)} plugin pages ({len(LANGS)} langs)!")


if __name__ == "__main__":
    main()
