import io
import json
import os
import shutil
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
JAR_1214 = Path(os.environ["APPDATA"]) / ".minecraft" / "versions" / "1.21.4" / "1.21.4.jar"
RAW_BASE = "https://raw.githubusercontent.com/Pinou007/ExtraSurvival/main/Datapacks"

try:
    FONT_TITLE = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 22)
    FONT_REG = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)
    FONT_BOLD = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 15)
    FONT_SM = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 13)
except Exception:
    FONT_TITLE = FONT_REG = FONT_BOLD = FONT_SM = ImageFont.load_default()


def load_jar_tex(inner: str, size: int = 40) -> Image.Image | None:
    if not JAR_1214.exists():
        return None
    try:
        with zipfile.ZipFile(JAR_1214, "r") as zf:
            raw = zf.read(inner)
            im = Image.open(io.BytesIO(raw)).convert("RGBA")
            return im.resize((size, size), Image.Resampling.NEAREST)
    except Exception:
        return None


def make_mob_face(entity_tex: str, uv=(8, 8, 16, 16), size: int = 40) -> Image.Image | None:
    if not JAR_1214.exists():
        return None
    try:
        with zipfile.ZipFile(JAR_1214, "r") as zf:
            im = Image.open(io.BytesIO(zf.read(entity_tex))).convert("RGBA")
            return im.crop(uv).resize((size, size), Image.Resampling.NEAREST)
    except Exception:
        return None


def make_banner(title: str, subtitle: str, cards: list[tuple[str, str, Image.Image | None]], out_path: Path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cols = min(3, max(1, len(cards)))
    rows = (len(cards) + cols - 1) // cols
    cw, ch = 290, 74
    pad_x, pad_top, gap = 24, 78, 14
    W = pad_x * 2 + cols * cw + (cols - 1) * gap
    H = pad_top + rows * ch + (rows - 1) * gap + 24

    img = Image.new("RGBA", (W, H), (22, 24, 28, 255))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([4, 4, W - 5, H - 5], radius=14, outline=(52, 57, 66, 255), width=2)
    d.text((pad_x, 18), title, font=FONT_TITLE, fill=(245, 247, 250, 255))
    d.text((pad_x, 46), subtitle, font=FONT_SM, fill=(155, 165, 180, 255))

    for i, (head, desc, spr) in enumerate(cards):
        r, c = divmod(i, cols)
        x = pad_x + c * (cw + gap)
        y = pad_top + r * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=(32, 35, 42, 255), outline=(62, 68, 80, 255), width=1)
        d.rounded_rectangle([x + 10, y + 12, x + 60, y + 62], radius=8, fill=(20, 22, 26, 255))
        if spr:
            spr_r = spr.resize((40, 40), Image.Resampling.NEAREST)
            img.alpha_composite(spr_r, (x + 15, y + 17))
        d.text((x + 72, y + 14), head[:26], font=FONT_BOLD, fill=(240, 242, 245, 255))
        d.text((x + 72, y + 38), desc[:34], font=FONT_SM, fill=(130, 215, 110, 255))

    img.save(out_path, format="PNG")


def main():
    # 1. ExtraMobHeads — full mob head drop chart
    mob_cards = [
        ("Zombie / Skeleton", "10% Base -> 19% Looting III", load_jar_tex("assets/minecraft/textures/item/bone.png")),
        ("Creeper / Spider", "10% Base -> 19% Looting III", make_mob_face("assets/minecraft/textures/entity/creeper/creeper.png")),
        ("Cow / Pig / Sheep", "10% Base -> 19% Looting III", make_mob_face("assets/minecraft/textures/entity/cow/cow.png", (6, 6, 14, 14))),
        ("Chicken / Squid / Slime", "10% Base -> 19% Looting III", make_mob_face("assets/minecraft/textures/entity/slime/slime.png", (8, 8, 16, 16))),
        ("Blaze / Enderman", "12% Base -> 21% Looting III", make_mob_face("assets/minecraft/textures/entity/blaze.png")),
        ("Wither Skeleton / Piglin", "12% Base -> 21% Looting III", load_jar_tex("assets/minecraft/textures/item/gold_ingot.png")),
        ("Mooshroom / Ocelot", "15% Base -> 27% Looting III", load_jar_tex("assets/minecraft/textures/block/red_mushroom.png")),
        ("Villager / Witch", "15% Base -> 27% Looting III", load_jar_tex("assets/minecraft/textures/item/emerald.png")),
        ("Ghast / Iron Golem / Guardian", "20% Base -> 35% Looting III", load_jar_tex("assets/minecraft/textures/item/ghast_tear.png")),
        ("Ender Dragon & Wither", "100% Guaranteed Boss Drop", load_jar_tex("assets/minecraft/textures/item/nether_star.png")),
    ]
    make_banner("ExtraMobHeads — Drop Rates", "100% of vanilla drops preserved • Boosted by Looting I-III", mob_cards, ROOT / "ExtraMobHeads/images/mob_heads_chart.png")

    # 2. ExtraMobEggDrops
    egg_cards = [
        ("Passive & Farm Mobs", "12% Base -> 21% Looting III", load_jar_tex("assets/minecraft/textures/item/cow_spawn_egg.png") or load_jar_tex("assets/minecraft/textures/item/turtle_egg.png")),
        ("Standard Hostile Mobs", "6% Base -> 12% Looting III", load_jar_tex("assets/minecraft/textures/item/creeper_spawn_egg.png") or load_jar_tex("assets/minecraft/textures/item/gunpowder.png")),
        ("Rare & Elite Mobs", "3% Base -> 6% Looting III", load_jar_tex("assets/minecraft/textures/item/warden_spawn_egg.png") or load_jar_tex("assets/minecraft/textures/item/echo_shard.png")),
    ]
    make_banner("ExtraMobEggDrops — 88 Official Spawn Eggs", "Balanced drop tiers across all mobs in Minecraft Java", egg_cards, ROOT / "ExtraMobEggDrops/images/egg_drops_chart.png")

    # 3. ExtraMultitool
    tool_cards = [
        ("Stone -> Netherite Tiers", "4 Gradient OmniTool Tiers", load_jar_tex("assets/minecraft/textures/item/netherite_pickaxe.png")),
        ("Wood -> Auto Axe", "Logs, Planks & Chests", load_jar_tex("assets/minecraft/textures/item/diamond_axe.png")),
        ("Dirt / Sand -> Auto Shovel", "Instant Shovel Morph", load_jar_tex("assets/minecraft/textures/item/diamond_shovel.png")),
        ("Crops -> Auto Hoe", "Leaves, Hay & Farmland", load_jar_tex("assets/minecraft/textures/item/diamond_hoe.png")),
        ("Mobs -> Auto Sword", "PvE & PvP Combat Mode", load_jar_tex("assets/minecraft/textures/item/diamond_sword.png")),
        ("Enchants & Durability Kept", "100% Preserved On Morph", load_jar_tex("assets/minecraft/textures/item/enchanted_book.png")),
    ]
    make_banner("ExtraMultitool — Adaptive OmniTool", "Auto-adapts to every block & mob while keeping enchants", tool_cards, ROOT / "ExtraMultitool/images/multitool_overview.png")

    # 4. ExtraStackUnlocker
    stack_cards = [
        ("Ender Pearls (64 / 99)", "Default 16 -> 64 or 99", load_jar_tex("assets/minecraft/textures/item/ender_pearl.png")),
        ("Potions & Splash (64)", "Stackable Healing & Buffs", load_jar_tex("assets/minecraft/textures/item/potion.png")),
        ("Enchanted Books (64)", "Clean Storage & Anvils", load_jar_tex("assets/minecraft/textures/item/enchanted_book.png")),
        ("Totems of Undying (64)", "Presets: 16 / 64 / 99", load_jar_tex("assets/minecraft/textures/item/totem_of_undying.png")),
        ("Buckets & Saddles (64)", "Milk, Water, Lava & Gear", load_jar_tex("assets/minecraft/textures/item/bucket.png")),
        ("Snowballs & Eggs (64)", "Full 64-Stack Combat", load_jar_tex("assets/minecraft/textures/item/snowball.png")),
    ]
    make_banner("ExtraStackUnlocker (1.20.5 – 26.2+)", "Switch stack limits live: /function extrastackunlocker:set_64 | set_99", stack_cards, ROOT / "ExtraStackUnlocker/images/stacks_overview.png")

    # 5. ExtraWorldHeight & other showcase cards
    make_banner("ExtraWorldHeight (1.18 – 26.2+)", "4,064-block vertical Overworld + 1.20.5+ reach presets", [
        ("Y = -2032 to +2031", "Maximum Vanilla Bounds", load_jar_tex("assets/minecraft/textures/block/bedrock.png")),
        ("Reach 8 / 12 / 20 Blocks", "/function extraworldheight:reach_*", load_jar_tex("assets/minecraft/textures/item/spyglass.png")),
        ("Megabuild Ready", "Safe World Dimension Setup", load_jar_tex("assets/minecraft/textures/block/scaffolding_top.png")),
    ], ROOT / "ExtraWorldHeight/images/overview.png")

    make_banner("ExtraAntiMobGrief", "Zero block destruction + optional Phantom toggle", [
        ("Creeper & Ghast Safe", "Explosions deal 0 block dmg", load_jar_tex("assets/minecraft/textures/block/tnt_side.png")),
        ("Enderman & Wither Safe", "No stolen or broken blocks", load_jar_tex("assets/minecraft/textures/item/ender_eye.png")),
        ("Interactive /settings", "Toggle Phantom protection", load_jar_tex("assets/minecraft/textures/item/comparator.png")),
    ], ROOT / "ExtraAntiMobGrief/images/overview.png")

    make_banner("ExtraDeathBan (1.16 – 26.2+)", "Spectator lock at death block + live MM:SS countdown title", [
        ("DeathBan (5m / 10m / 30m)", "Configurable via /function", load_jar_tex("assets/minecraft/textures/item/clock_00.png")),
        ("Exact Death Block Lock", "Spectator Mode in Place", load_jar_tex("assets/minecraft/textures/block/soul_sand.png")),
        ("Live MM:SS Screen Title", "Instant Admin unban_all", load_jar_tex("assets/minecraft/textures/item/totem_of_undying.png")),
    ], ROOT / "ExtraDeathBan/images/overview.png")

    make_banner("ExtraEnderPocket (1.16 – 26.2+)", "Non-placeable portable Ender Chest item for every dimension", [
        ("Non-Placeable Item", "Never places against walls", load_jar_tex("assets/minecraft/textures/item/ender_eye.png")),
        ("Overworld, Nether & End", "Right-click anywhere to open", load_jar_tex("assets/minecraft/textures/block/obsidian.png")),
        ("Direct Give Command", "/function extraenderpocket:give", load_jar_tex("assets/minecraft/textures/item/ender_pearl.png")),
    ], ROOT / "ExtraEnderPocket/images/overview.png")

    # 6. Dedicated banners for all remaining datapacks
    make_banner("ExtraNoPhantoms (1.16 – 26.2+)", "Disables natural & manual Phantom spawning with chat notice", [
        ("No Night Phantoms", "Disables doInsomnia spawning", make_mob_face("assets/minecraft/textures/entity/phantom.png", (0, 0, 8, 8)) or load_jar_tex("assets/minecraft/textures/item/phantom_membrane.png")),
        ("Spawn Eggs Blocked", "Cancels manual phantom eggs", load_jar_tex("assets/minecraft/textures/item/phantom_spawn_egg.png") or load_jar_tex("assets/minecraft/textures/item/phantom_membrane.png")),
        ("Toggleable Anytime", "enable / disable / status", load_jar_tex("assets/minecraft/textures/item/red_bed.png")),
    ], ROOT / "ExtraNoPhantoms/images/overview.png")

    make_banner("ExtraPlayerHeadDrop (1.16 – 26.2+)", "Rewards PvP kills with the defeated player's live skin head", [
        ("Live Player Skin", "Uses native fill_player_head", make_mob_face("assets/minecraft/textures/entity/player/wide/steve.png")),
        ("PvP Eliminations Only", "Clean player-vs-player drop", load_jar_tex("assets/minecraft/textures/item/diamond_sword.png")),
        ("Hot Toggle Commands", "enable / disable / status", load_jar_tex("assets/minecraft/textures/item/comparator.png")),
    ], ROOT / "ExtraPlayerHeadDrop/images/overview.png")

    make_banner("ExtraOldPvP (1.16 – 26.2+)", "Classic 1.8 spam-click combat without weapon cooldown", [
        ("attack_speed = 1024", "Instant 1.8 swing speed", load_jar_tex("assets/minecraft/textures/item/diamond_sword.png")),
        ("Clean Restore to 4.0", "Safe toggle on disable", load_jar_tex("assets/minecraft/textures/item/golden_apple.png")),
        ("All Weapons Supported", "Swords, Axes & Tools", load_jar_tex("assets/minecraft/textures/item/netherite_sword.png")),
    ], ROOT / "ExtraOldPvP/images/overview.png")

    make_banner("ExtraMobHealthBar (1.16 – 26.2+)", "Dynamic ❤ heart bar above damaged mobs for 5 seconds", [
        ("Heart Emojis ❤", "Reflects exact remaining HP", load_jar_tex("assets/minecraft/textures/item/glistering_melon_slice.png")),
        ("Named Pets Protected", "Never overwrites nametags", load_jar_tex("assets/minecraft/textures/item/name_tag.png")),
        ("Auto-Hides After 5s", "Zero permanent clutter", load_jar_tex("assets/minecraft/textures/item/clock_00.png")),
    ], ROOT / "ExtraMobHealthBar/images/overview.png")

    make_banner("ExtraMineableSpawner (1.16 – 26.2+)", "Mine dungeon spawners and preserve their exact mob SpawnData", [
        ("Mine With Any Pickaxe", "Drops ready-to-place spawner", load_jar_tex("assets/minecraft/textures/item/diamond_pickaxe.png")),
        ("Exact Mob Preserved", "Zombie, Skeleton, Blaze, Spider", load_jar_tex("assets/minecraft/textures/block/spawner.png")),
        ("Base Farm Friendly", "Re-place anywhere safely", load_jar_tex("assets/minecraft/textures/item/iron_bars.png")),
    ], ROOT / "ExtraMineableSpawner/images/overview.png")

    make_banner("ExtraSleepAnytime (1.17 – 26.2+)", "Click any bed day or night to skip +24000 ticks & clear rain", [
        ("Daytime Bed Skip", "Works even at high noon", load_jar_tex("assets/minecraft/textures/item/red_bed.png")),
        ("Clears Rain & Storms", "Instant sunny weather reset", load_jar_tex("assets/minecraft/textures/item/sunflower.png")),
        ("1-Player Sleep Ready", "playersSleepingPercentage = 0", load_jar_tex("assets/minecraft/textures/item/clock_00.png")),
    ], ROOT / "ExtraSleepAnytime/images/overview.png")

    make_banner("ExtraNoLocateBar (1.21.6 – 26.2+)", "Automatically disables the 1.21.6+ multiplayer Locator Bar", [
        ("Disables locatorBar", "Default OFF on world load", load_jar_tex("assets/minecraft/textures/item/compass_00.png")),
        ("Secret Bases & UHC", "Keeps player positions private", load_jar_tex("assets/minecraft/textures/item/spyglass.png")),
        ("1.21.6+ Native Rule", "Toggleable anytime by command", load_jar_tex("assets/minecraft/textures/item/comparator.png")),
    ], ROOT / "ExtraNoLocateBar/images/overview.png")

    make_banner("ExtraHyperSurvival (1.16 – 26.2+)", "All-in-one bundle uniting all Extra* modules cleanly", [
        ("Zero Loot Conflicts", "MobHeads + EggDrops merged", load_jar_tex("assets/minecraft/textures/item/nether_star.png")),
        ("Every Module Toggleable", "Control each feature live", load_jar_tex("assets/minecraft/textures/item/command_block_minecart.png") or load_jar_tex("assets/minecraft/textures/item/redstone.png")),
        ("1.16 – 26.2+ Ready", "Multi-version overlays built-in", load_jar_tex("assets/minecraft/textures/block/grass_block_side.png")),
    ], ROOT / "ExtraHyperSurvival/images/overview.png")

    make_banner("ExtraLetterHeads (1.16 – 26.2+)", "2,748+ verified A-Z, 0-9 & symbol heads across 52 themes", [
        ("52 Block Themes", "Oak, Quartz, Gold, Rainbow...", load_jar_tex("assets/minecraft/textures/block/oak_planks.png")),
        ("Theme, Letter & Char", "/function extraletterheads:*", load_jar_tex("assets/minecraft/textures/item/name_tag.png")),
        ("Instant Shulker Kits", "give_all & give_tout commands", load_jar_tex("assets/minecraft/textures/block/shulker_box.png")),
    ], ROOT / "ExtraLetterHeads/images/overview.png")

    # Export small crisp 32x32 mini-icons for website tables
    mob_icon_dir = ROOT.parent / "site" / "assets" / "mobs"
    mob_icon_dir.mkdir(parents=True, exist_ok=True)
    mini_icons = {
        "ender_dragon": load_jar_tex("assets/minecraft/textures/item/nether_star.png", 32),
        "wither": make_mob_face("assets/minecraft/textures/entity/wither/wither.png", (8, 8, 16, 16), 32),
        "ghast": make_mob_face("assets/minecraft/textures/entity/ghast/ghast.png", (16, 16, 32, 32), 32),
        "iron_golem": make_mob_face("assets/minecraft/textures/entity/iron_golem/iron_golem.png", (8, 8, 16, 16), 32),
        "guardian": make_mob_face("assets/minecraft/textures/entity/guardian.png", (16, 16, 32, 32), 32),
        "mooshroom": make_mob_face("assets/minecraft/textures/entity/cow/red_mooshroom.png", (6, 6, 14, 14), 32),
        "villager": make_mob_face("assets/minecraft/textures/entity/villager/villager.png", (8, 8, 16, 16), 32),
        "witch": make_mob_face("assets/minecraft/textures/entity/witch.png", (8, 8, 16, 16), 32),
        "blaze": make_mob_face("assets/minecraft/textures/entity/blaze.png", (8, 8, 16, 16), 32),
        "enderman": make_mob_face("assets/minecraft/textures/entity/enderman/enderman.png", (8, 8, 16, 16), 32),
        "wither_skeleton": make_mob_face("assets/minecraft/textures/entity/skeleton/wither_skeleton.png", (8, 8, 16, 16), 32),
        "piglin": make_mob_face("assets/minecraft/textures/entity/piglin/piglin.png", (8, 8, 16, 16), 32),
        "zombie": make_mob_face("assets/minecraft/textures/entity/zombie/zombie.png", (8, 8, 16, 16), 32),
        "skeleton": make_mob_face("assets/minecraft/textures/entity/skeleton/skeleton.png", (8, 8, 16, 16), 32),
        "creeper": make_mob_face("assets/minecraft/textures/entity/creeper/creeper.png", (8, 8, 16, 16), 32),
        "spider": make_mob_face("assets/minecraft/textures/entity/spider/spider.png", (40, 12, 48, 20), 32),
        "cow": make_mob_face("assets/minecraft/textures/entity/cow/cow.png", (6, 6, 14, 14), 32),
        "pig": make_mob_face("assets/minecraft/textures/entity/pig/pig.png", (8, 8, 16, 16), 32),
        "sheep": make_mob_face("assets/minecraft/textures/entity/sheep/sheep.png", (8, 8, 16, 16), 32),
        "slime": make_mob_face("assets/minecraft/textures/entity/slime/slime.png", (8, 8, 16, 16), 32),
        "phantom": make_mob_face("assets/minecraft/textures/entity/phantom.png", (0, 0, 8, 8), 32) or load_jar_tex("assets/minecraft/textures/item/phantom_membrane.png", 32),
        "steve": make_mob_face("assets/minecraft/textures/entity/player/wide/steve.png", (8, 8, 16, 16), 32),
        "egg_passive": load_jar_tex("assets/minecraft/textures/item/cow_spawn_egg.png", 32) or load_jar_tex("assets/minecraft/textures/item/egg.png", 32),
        "egg_hostile": load_jar_tex("assets/minecraft/textures/item/creeper_spawn_egg.png", 32) or load_jar_tex("assets/minecraft/textures/item/gunpowder.png", 32),
        "egg_rare": load_jar_tex("assets/minecraft/textures/item/warden_spawn_egg.png", 32) or load_jar_tex("assets/minecraft/textures/item/echo_shard.png", 32),
    }
    for k, im in mini_icons.items():
        if im is not None:
            im.save(mob_icon_dir / f"{k}.png", format="PNG")

    # Copy all Datapacks/*/images/*.png into site/assets/packs/<pack>/
    site_packs_img = ROOT.parent / "site" / "assets" / "packs"
    for pdir in ROOT.glob("Extra*"):
        imdir = pdir / "images"
        if imdir.exists():
            dst = site_packs_img / pdir.name
            dst.mkdir(parents=True, exist_ok=True)
            for f in imdir.glob("*.png"):
                shutil.copy2(f, dst / f.name)
    print("Generated all pack visual infographics and synced to site/assets/packs/!")


if __name__ == "__main__":
    main()
