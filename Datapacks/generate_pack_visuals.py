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

    make_banner("ExtraDeathBan & ExtraOldPvP", "Competitive survival & 1.8 spam-click combat", [
        ("DeathBan (5m / 10m / 30m)", "Spectator Lock + Title MM:SS", load_jar_tex("assets/minecraft/textures/item/clock_00.png")),
        ("1.8 Spam-Click PvP", "attack_speed = 1024", load_jar_tex("assets/minecraft/textures/item/diamond_sword.png")),
        ("Player Head Tropies", "Live Skin via fill_player_head", make_mob_face("assets/minecraft/textures/entity/player/wide/steve.png")),
    ], ROOT / "ExtraDeathBan/images/overview.png")

    make_banner("ExtraEnderPocket & ExtraMineableSpawner", "Portable Ender storage & silk-mined dungeon spawners", [
        ("Non-Placeable Item", "Works Overworld, Nether & End", load_jar_tex("assets/minecraft/textures/item/ender_eye.png")),
        ("Mineable Spawners", "Keeps Exact SpawnData Mob", load_jar_tex("assets/minecraft/textures/block/spawner.png")),
        ("Sleep Anytime", "Daytime +24000 ticks + clear", load_jar_tex("assets/minecraft/textures/item/red_bed.png")),
    ], ROOT / "ExtraEnderPocket/images/overview.png")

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
