import json
import os
import shutil
import zipfile
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from letter_heads_gen import build_letterheads as _build_letterheads_impl, write_letterheads_to_zip

ROOT = Path(__file__).resolve().parent
MODS_ROOT = ROOT.parent / "Mods"
MC_VERSIONS = Path(os.environ["APPDATA"]) / ".minecraft" / "versions"

JAR_1201 = MC_VERSIONS / "1.20.1" / "1.20.1.jar"
JAR_1214 = MC_VERSIONS / "1.21.4" / "1.21.4.jar"
JAR_262  = MC_VERSIONS / "26.2" / "26.2.jar"


def write_json(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.lstrip("\n").rstrip() + "\n", encoding="utf-8")


def zip_dir(src_dir: Path, out_file: Path):
    out_file.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(src_dir.rglob("*")):
            if fp.is_file():
                zf.write(fp, fp.relative_to(src_dir))


# ============================================================================
# 1. MINECRAFT-INSPIRED ROUNDED PICTOGRAM ICONS (128x128)
# ============================================================================

def _smooth_mc_mask(mask_l: Image.Image, blur_r: float = 3.5) -> Image.Image:
    """Turn a crisp pixelated mask into slightly-rounded, anti-aliased chunky silhouette."""
    blurred = mask_l.filter(ImageFilter.GaussianBlur(radius=blur_r))
    return blurred.point(lambda a: max(0, min(255, int((a - 92) * 3.8))))


def _jar_sprite_mask(jar_path: Path, inner_path: str, box: int = 330, dark_cutout_thresh: int | None = None,
                     invert_thresh: bool = False, rotate_deg: float = 0.0) -> tuple[Image.Image, Image.Image | None]:
    """Load a vanilla Minecraft PNG from JAR, crop opaque region, scale chunky, softly round corners."""
    with zipfile.ZipFile(jar_path) as zf:
        im = Image.open(zf.open(inner_path)).convert("RGBA")
    if rotate_deg:
        im = im.rotate(rotate_deg, resample=Image.Resampling.NEAREST, expand=True)
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    w, h = im.size
    scale = min(box / max(1, w), box / max(1, h))
    nw, nh = max(1, int(round(w * scale))), max(1, int(round(h * scale)))
    im_up = im.resize((nw, nh), Image.Resampling.NEAREST)

    alpha = im_up.getchannel("A").point(lambda a: 255 if a > 120 else 0)
    # Pad slightly so Gaussian blur never clips borders
    canvas_a = Image.new("L", (box + 40, box + 40), 0)
    ox = (canvas_a.width - nw) // 2
    oy = (canvas_a.height - nh) // 2
    canvas_a.paste(alpha, (ox, oy))
    sil = _smooth_mc_mask(canvas_a, blur_r=4.2)

    cut = None
    if dark_cutout_thresh is not None:
        r, g, b, a = im_up.split()
        lum = Image.new("L", (nw, nh), 0)
        lpx = lum.load()
        apx, rpx, gpx, bpx = a.load(), r.load(), g.load(), b.load()
        for y in range(nh):
            for x in range(nw):
                if apx[x, y] > 120:
                    br = (rpx[x, y] + gpx[x, y] + bpx[x, y]) // 3
                    hit = (br > dark_cutout_thresh) if invert_thresh else (br < dark_cutout_thresh)
                    if hit:
                        lpx[x, y] = 255
        canvas_c = Image.new("L", (box + 40, box + 40), 0)
        canvas_c.paste(lum, (ox, oy))
        cut = _smooth_mc_mask(canvas_c, blur_r=2.8)
    return sil, cut


def _paste_mask(base: Image.Image, mask: Image.Image, color: tuple[int, int, int, int], center: tuple[int, int]):
    patch = Image.new("RGBA", mask.size, color)
    patch.putalpha(mask)
    x = center[0] - mask.width // 2
    y = center[1] - mask.height // 2
    base.alpha_composite(patch, (x, y))


def _draw_pixel_grid(d: ImageDraw.ImageDraw, grid: list[str], x0: int, y0: int, cell: int,
                     fg=(255, 255, 255, 255), bg=(11, 12, 16, 255), radius: int = 5):
    for row_i, row in enumerate(grid):
        for col_i, ch in enumerate(row):
            if ch == "#":
                px = x0 + col_i * cell
                py = y0 + row_i * cell
                d.rounded_rectangle([px, py, px + cell, py + cell], radius=radius, fill=fg)
            elif ch == ".":
                px = x0 + col_i * cell
                py = y0 + row_i * cell
                d.rounded_rectangle([px, py, px + cell, py + cell], radius=radius, fill=bg)


def make_pictogram(symbol: str, accent: tuple[int, int, int] = (255, 255, 255), size: int = 128) -> Image.Image:
    """Create sleek Modrinth/Sodium-style slightly-rounded dark icons with bold Minecraft white pictograms."""
    S = 512
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Subtle Modrinth/Lithium rounded black square (#0B0C10)
    pad = 12
    rad = 72
    d.rounded_rectangle([pad, pad, S - pad, S - pad], radius=rad,
                        fill=(11, 12, 16, 255), outline=(34, 38, 46, 255), width=5)

    cx, cy = S // 2, S // 2
    wht = (255, 255, 255, 255)
    blk = (11, 12, 16, 255)
    jar = JAR_1214 if JAR_1214.exists() else JAR_262

    if symbol == "phantom":
        # Classic top-down Minecraft Phantom silhouette + bold slash
        d.polygon([
            (cx, 134), (cx + 42, 174), (cx + 36, 206),
            (418, 224), (370, 294), (330, 278), (288, 304), (cx + 28, 270),
            (cx + 20, 342), (cx + 12, 396), (cx - 12, 396), (cx - 20, 342),
            (cx - 28, 270), (224, 304), (182, 278), (142, 294), (94, 224),
            (cx - 36, 206), (cx - 42, 174),
        ], fill=wht)
        # Wing ribs / phantom head & glowing-cutout eyes
        d.rounded_rectangle([cx - 34, 152, cx - 10, 174], radius=4, fill=blk)
        d.rounded_rectangle([cx + 10, 152, cx + 34, 174], radius=4, fill=blk)
        d.line([(128, 388), (384, 132)], fill=blk, width=48)
        d.line([(128, 388), (384, 132)], fill=wht, width=26)
        d.ellipse([115, 375, 141, 401], fill=wht)
        d.ellipse([371, 119, 397, 145], fill=wht)

    elif symbol == "shield":
        # ExtraAntiMobGrief: Creeper exploding (Creeper head + crisp blast rays)
        # Bold explosion blast rays around the creeper
        rays = [
            [(256, 74), (274, 132), (238, 132)],
            [(256, 438), (274, 380), (238, 380)],
            [(74, 256), (132, 238), (132, 274)],
            [(438, 256), (380, 238), (380, 274)],
            [(108, 108), (168, 144), (144, 168)],
            [(404, 108), (368, 168), (344, 144)],
            [(108, 404), (144, 344), (168, 368)],
            [(404, 404), (344, 368), (368, 344)],
        ]
        for poly in rays:
            d.polygon(poly, fill=wht)
        # Boxy rounded Creeper head in center
        d.rounded_rectangle([146, 146, 366, 366], radius=24, fill=wht, outline=blk, width=10)
        # Creeper eyes
        d.rounded_rectangle([178, 186, 232, 240], radius=6, fill=blk)
        d.rounded_rectangle([280, 186, 334, 240], radius=6, fill=blk)
        # Classic Creeper frown mouth
        d.rectangle([232, 238, 280, 294], fill=blk)
        d.rectangle([204, 266, 308, 320], fill=blk)
        d.rectangle([204, 314, 234, 342], fill=blk)
        d.rectangle([278, 314, 308, 342], fill=blk)

    elif symbol == "head":
        # Classic Minecraft skull / mob head
        d.rounded_rectangle([136, 122, 376, 338], radius=42, fill=wht)
        d.rounded_rectangle([188, 312, 324, 386], radius=16, fill=wht)
        d.rounded_rectangle([172, 196, 232, 256], radius=12, fill=blk)
        d.rounded_rectangle([280, 196, 340, 256], radius=12, fill=blk)
        d.polygon([(cx, 264), (cx - 20, 304), (cx + 20, 304)], fill=blk)
        for tx in (222, 256, 290):
            d.line([(tx, 344), (tx, 388)], fill=blk, width=12)

    elif symbol == "egg":
        # ExtraMobEggDrops: Minecraft Turtle Egg silhouette with crisp speckles
        if jar.exists():
            sil, _ = _jar_sprite_mask(jar, "assets/minecraft/textures/item/turtle_egg.png", box=330)
            _paste_mask(img, sil, wht, (cx, cy))
        else:
            d.ellipse([156, 114, 356, 398], fill=wht)
        # Clean Minecraft turtle egg pixel speckles cut cleanly inside
        for sx, sy, sw, sh in [(216, 190, 34, 34), (274, 236, 38, 34), (206, 286, 30, 30), (264, 324, 34, 28)]:
            d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=7, fill=blk)

    elif symbol == "sword":
        # ExtraOldPvP: Official Minecraft sword silhouette in crisp rounded white
        if jar.exists():
            sil, _ = _jar_sprite_mask(jar, "assets/minecraft/textures/item/diamond_sword.png", box=348)
            _paste_mask(img, sil, wht, (cx, cy))
            # Clean fuller groove along blade + crossguard notch for extra readability
            d.line([(236, 276), (344, 168)], fill=blk, width=14)
        else:
            d.line([(136, 376), (376, 136)], fill=wht, width=36)

    elif symbol == "height":
        # Build height vertical limits
        d.rounded_rectangle([128, 102, 384, 130], radius=12, fill=wht)
        d.rounded_rectangle([128, 382, 384, 410], radius=12, fill=wht)
        d.line([(cx, 174), (cx, 338)], fill=wht, width=32)
        d.polygon([(cx, 140), (188, 214), (324, 214)], fill=wht)
        d.polygon([(cx, 372), (188, 298), (324, 298)], fill=wht)

    elif symbol == "stack":
        # ExtraStackUnlocker: Vanilla Ender Pearl with bold chunky "64" badge
        if jar.exists():
            sil, _ = _jar_sprite_mask(jar, "assets/minecraft/textures/item/ender_pearl.png", box=286)
            _paste_mask(img, sil, wht, (206, 206))
            # Iconic pearl gleam arcs in black inside pearl
            d.arc([124, 124, 288, 288], 200, 265, fill=blk, width=14)
            d.ellipse([212, 162, 248, 198], fill=blk)
        else:
            d.ellipse([90, 90, 322, 322], fill=wht)
        # Bold rounded pill + large crisp "64"
        d.rounded_rectangle([206, 250, 444, 430], radius=34, fill=blk, outline=wht, width=14)
        # Draw chunky pixel-geometric "6" and "4" for guaranteed thick legibility at 128px
        g6 = [
            " #### ",
            "##    ",
            "##### ",
            "##  ##",
            "##  ##",
            " #### ",
        ]
        g4 = [
            "##  ##",
            "##  ##",
            "######",
            "    ##",
            "    ##",
            "    ##",
        ]
        _draw_pixel_grid(d, g6, 232, 286, 15, fg=wht, radius=3)
        _draw_pixel_grid(d, g4, 332, 286, 15, fg=wht, radius=3)

    elif symbol == "heart":
        # ExtraMobHealthBar: Classic Minecraft HUD pixel heart softly rounded
        if jar.exists():
            sil, _ = _jar_sprite_mask(jar, "assets/minecraft/textures/gui/sprites/hud/heart/full.png", box=336)
            _paste_mask(img, sil, wht, (cx, cy))
        else:
            d.ellipse([116, 134, 262, 280], fill=wht)
            d.ellipse([250, 134, 396, 280], fill=wht)
            d.polygon([(126, 232), (386, 232), (cx, 392)], fill=wht)
        # Classic Minecraft upper-left shine cutout inside heart
        d.rounded_rectangle([162, 174, 192, 204], radius=6, fill=blk)

    elif symbol == "tool":
        # ExtraMultitool: Crisp crossed Minecraft Pickaxe + Axe in X formation
        if jar.exists():
            s_pick, _ = _jar_sprite_mask(jar, "assets/minecraft/textures/item/diamond_pickaxe.png", box=310)
            s_axe, _ = _jar_sprite_mask(jar, "assets/minecraft/textures/item/diamond_axe.png", box=310)
            s_axe_f = s_axe.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            _paste_mask(img, s_pick, wht, (cx, cy))
            _paste_mask(img, s_axe_f.filter(ImageFilter.MaxFilter(21)), blk, (cx, cy))
            _paste_mask(img, s_axe_f, wht, (cx, cy))
        else:
            d.line([(136, 376), (344, 168)], fill=wht, width=32)

    elif symbol == "ender":
        # ExtraEnderPocket: Isometric Ender Chest + pocket/Eye emblem hovering above
        # Top lid diamond
        d.polygon([(cx, 176), (384, 232), (cx, 288), (128, 232)], fill=wht)
        # Left & right front faces of chest body
        d.polygon([(128, 250), (cx - 6, 306), (cx - 6, 404), (128, 348)], fill=wht)
        d.polygon([(384, 250), (cx + 6, 306), (cx + 6, 404), (384, 348)], fill=wht)
        # Chest latch on left front edge
        d.rounded_rectangle([cx - 32, 276, cx - 10, 316], radius=4, fill=blk)
        # Floating Ender Eye above chest
        d.ellipse([cx - 62, 96, cx + 62, 170], fill=blk, outline=wht, width=12)
        d.rounded_rectangle([cx - 14, 114, cx + 14, 152], radius=8, fill=wht)

    elif symbol == "player":
        # ExtraPlayerHeadDrop: Detailed Steve-style Minecraft player head with stepped hair fringe
        d.rounded_rectangle([128, 124, 384, 380], radius=32, fill=wht)
        # Classic Steve stepped hairline cutout (keeps hair attached on sides!)
        d.rectangle([160, 176, 352, 196], fill=blk)
        d.rectangle([160, 196, 184, 214], fill=blk)
        d.rectangle([328, 196, 352, 214], fill=blk)
        # Detailed Minecraft eyes (outer iris + bright sclera)
        d.rounded_rectangle([162, 236, 226, 268], radius=4, fill=blk)
        d.rounded_rectangle([286, 236, 350, 268], radius=4, fill=blk)
        d.rectangle([164, 240, 194, 264], fill=wht)
        d.rectangle([318, 240, 348, 264], fill=wht)
        # Nose + classic Steve beard / mouth frame
        d.rectangle([238, 278, 274, 304], fill=blk)
        d.rectangle([206, 304, 238, 356], fill=blk)
        d.rectangle([274, 304, 306, 356], fill=blk)
        d.rectangle([238, 332, 274, 356], fill=blk)

    elif symbol == "ban":
        # ExtraDeathBan: Clear Death Skull with X-eyes + prohibition ban ring
        d.rounded_rectangle([166, 146, 346, 318], radius=38, fill=wht)
        d.rounded_rectangle([204, 294, 308, 354], radius=14, fill=wht)
        # X-eyes for death
        for ex in (212, 300):
            d.line([(ex - 20, 202), (ex + 20, 242)], fill=blk, width=12)
            d.line([(ex + 20, 202), (ex - 20, 242)], fill=blk, width=12)
        d.polygon([(cx, 256), (cx - 14, 284), (cx + 14, 284)], fill=blk)
        for tx in (232, 256, 280):
            d.line([(tx, 322), (tx, 354)], fill=blk, width=10)
        # Outer prohibition ring + slash cleanly framing skull
        d.ellipse([96, 96, 416, 416], outline=wht, width=26)
        d.line([(144, 368), (368, 144)], fill=blk, width=42)
        d.line([(144, 368), (368, 144)], fill=wht, width=22)

    elif symbol == "spawner":
        # ExtraMineableSpawner: Spawner cage on lower-left + Minecraft Pickaxe beside it
        d.rounded_rectangle([104, 174, 316, 386], radius=24, outline=wht, width=20)
        d.line([(104, 244), (316, 244)], fill=wht, width=12)
        d.line([(104, 316), (316, 316)], fill=wht, width=12)
        d.line([(174, 174), (174, 386)], fill=wht, width=12)
        d.line([(246, 174), (246, 386)], fill=wht, width=12)
        d.ellipse([174, 244, 246, 316], fill=wht)
        # Pickaxe superimposed cleanly at upper-right
        if jar.exists():
            s_pick, _ = _jar_sprite_mask(jar, "assets/minecraft/textures/item/diamond_pickaxe.png", box=220)
            halo = s_pick.filter(ImageFilter.MaxFilter(15))
            _paste_mask(img, halo, blk, (342, 174))
            _paste_mask(img, s_pick, wht, (342, 174))

    elif symbol == "bed":
        d.rounded_rectangle([110, 260, 402, 326], radius=16, fill=wht)
        d.rounded_rectangle([120, 206, 204, 252], radius=16, fill=wht)
        d.rounded_rectangle([110, 326, 144, 384], radius=8, fill=wht)
        d.rounded_rectangle([368, 326, 402, 384], radius=8, fill=wht)
        d.ellipse([296, 112, 388, 204], fill=wht)
        d.ellipse([322, 104, 404, 186], fill=blk)

    elif symbol == "locate":
        d.rounded_rectangle([108, 232, 404, 280], radius=20, outline=wht, width=18)
        d.polygon([(cx, 194), (cx - 26, 232), (cx + 26, 232)], fill=wht)
        d.line([(144, 368), (368, 144)], fill=blk, width=42)
        d.line([(144, 368), (368, 144)], fill=wht, width=24)

    elif symbol == "craft":
        # ExtraCraftRecipes: Iconic isometric Minecraft Crafting Table
        # Top diamond 3x3 crafting grid
        d.polygon([(cx, 106), (392, 182), (cx, 258), (120, 182)], fill=wht)
        for t in (1 / 3, 2 / 3):
            # Grid lines on isometric top
            p1x, p1y = 120 + t * (cx - 120), 182 - t * (182 - 106)
            p2x, p2y = cx + t * (392 - cx), 258 - t * (258 - 182)
            d.line([(p1x, p1y), (p2x, p2y)], fill=blk, width=10)
            q1x, q1y = cx + t * (392 - cx), 106 + t * (182 - 106)
            q2x, q2y = 120 + t * (cx - 120), 182 + t * (258 - 182)
            d.line([(q1x, q1y), (q2x, q2y)], fill=blk, width=10)
        # Left face with plank & hanging tool silhouette cutouts
        d.polygon([(120, 202), (cx - 6, 276), (cx - 6, 404), (120, 330)], fill=wht)
        d.polygon([(148, 250), (192, 276), (192, 334), (148, 308)], fill=blk)
        # Right face with saw/hammer stripes
        d.polygon([(392, 202), (cx + 6, 276), (cx + 6, 404), (392, 330)], fill=wht)
        d.line([(290, 286), (290, 358)], fill=blk, width=14)
        d.line([(338, 258), (338, 338)], fill=blk, width=14)

    elif symbol == "letterheads":
        # ExtraLetterHeads: Isometric Minecraft block head with crisp bold "A" carved on front
        d.polygon([(cx, 96), (400, 174), (cx, 252), (112, 174)], fill=wht)
        d.polygon([(112, 192), (cx - 6, 270), (cx - 6, 408), (112, 330)], fill=wht)
        d.polygon([(400, 192), (cx + 6, 270), (cx + 6, 408), (400, 330)], fill=wht)
        # Bold cutout letter "A" on left face + "+" / "B" accent on right face
        d.polygon([(142, 326), (178, 240), (218, 368), (196, 356), (188, 330), (168, 320), (160, 336)], fill=blk)
        d.polygon([(174, 274), (170, 304), (185, 312)], fill=wht)
        # Crisp number/badge motif on right face
        d.line([(296, 276), (364, 240)], fill=blk, width=18)
        d.line([(296, 322), (364, 286)], fill=blk, width=18)
        d.line([(296, 368), (344, 342)], fill=blk, width=18)

    elif symbol == "xray":
        # Texture Pack: HyperXray - glowing diamond revealed inside wireframe block cube
        pts = {
            "t": (cx, 114), "r": (384, 184), "c": (cx, 254), "l": (128, 184),
            "br": (384, 332), "bc": (cx, 402), "bl": (128, 332),
        }
        edges = [("t", "r"), ("r", "c"), ("c", "l"), ("l", "t"),
                 ("l", "bl"), ("c", "bc"), ("r", "br"),
                 ("bl", "bc"), ("bc", "br")]
        for a, b in edges:
            d.line([pts[a], pts[b]], fill=wht, width=18)
        for k in pts:
            px, py = pts[k]
            d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=wht)
        # Inner bright gem
        d.polygon([(cx, 204), (308, 260), (cx, 316), (204, 260)], fill=wht, outline=blk, width=8)

    elif symbol == "fonts":
        # Texture Pack: HyperFonts - Bold Minecraft-styled "Aa"
        gA = [
            " ### ",
            "#   #",
            "#####",
            "#   #",
            "#   #",
        ]
        ga = [
            "     ",
            " ### ",
            "   ##",
            " ####",
            "#   #",
            " ####",
        ]
        _draw_pixel_grid(d, gA, 112, 162, 32, fg=wht, radius=6)
        _draw_pixel_grid(d, ga, 284, 162, 24, fg=wht, radius=5)

    elif symbol == "grass":
        # Texture Pack: HyperBetterGrass - Isometric block wrapped cleanly with grass overhang
        # Solid top & upper rim
        d.polygon([(cx, 112), (388, 188), (cx, 264), (124, 188)], fill=wht)
        # Grass drape overhang along left and right sides
        d.polygon([
            (124, 202), (cx - 6, 278), (cx - 6, 354), (214, 334), (170, 344), (124, 294)
        ], fill=wht)
        d.polygon([
            (388, 202), (cx + 6, 278), (cx + 6, 354), (298, 328), (344, 342), (388, 294)
        ], fill=wht)
        # Subtle outline for bottom dirt block base
        d.line([(124, 202), (124, 340), (cx, 408), (388, 340), (388, 202)], fill=wht, width=16)

    else:
        # ExtraHyperSurvival: Crisp bold faceted Minecraft Diamond crystal
        d.polygon([
            (186, 124), (326, 124), (408, 214), (cx, 396), (104, 214)
        ], fill=wht)
        # Clean black crown & facet rib lines
        d.line([(104, 214), (408, 214)], fill=blk, width=14)
        d.line([(186, 124), (168, 214)], fill=blk, width=12)
        d.line([(326, 124), (344, 214)], fill=blk, width=12)
        d.line([(168, 214), (cx, 396)], fill=blk, width=12)
        d.line([(344, 214), (cx, 396)], fill=blk, width=12)
        d.polygon([(cx, 128), (296, 214), (cx, 354), (216, 214)], fill=None, outline=blk, width=10)

    return img.resize((size, size), Image.Resampling.LANCZOS)


# ============================================================================
# 2. MULTI-LOADER MOD JAR WRAPPER
# ============================================================================

def make_mod_jar(datapack_dir: Path, mod_id: str, display_name: str, desc: str, mc_range_forge: str, out_jar: Path, built_zip: Path | None = None):
    out_jar.parent.mkdir(parents=True, exist_ok=True)
    fabric_json = json.dumps({
        "schemaVersion": 1,
        "id": mod_id,
        "version": "1.1.0",
        "name": display_name,
        "description": desc,
        "authors": ["Pinou007"],
        "license": "MIT",
        "environment": "*",
        "depends": {"fabricloader": ">=0.14.0", "minecraft": ">=1.16.5"},
        "recommends": {"fabric-resource-loader-v0": "*", "fabric-api": "*"},
    }, indent=2)
    mods_toml = f'''
modLoader="lowcodefml"
loaderVersion="[1,)"
license="MIT"
showAsResourcePack=false

[[mods]]
modId="{mod_id}"
version="1.1.0"
displayName="{display_name}"
description="""{desc}"""

[[dependencies.{mod_id}]]
modId="minecraft"
mandatory=true
versionRange="{mc_range_forge}"
ordering="NONE"
side="BOTH"
'''.lstrip("\n")
    neo_toml = f'''
modLoader="lowcodefml"
loaderVersion="[1,)"
license="MIT"

[[mods]]
modId="{mod_id}"
version="1.1.0"
displayName="{display_name}"
description="""{desc}"""

[[dependencies.{mod_id}]]
modId="minecraft"
type="required"
versionRange="{mc_range_forge}"
ordering="NONE"
side="BOTH"
'''.lstrip("\n")

    if built_zip and built_zip.exists():
        shutil.copy2(built_zip, out_jar)
        with zipfile.ZipFile(out_jar, "a", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("fabric.mod.json", fabric_json)
            zf.writestr("META-INF/mods.toml", mods_toml)
            zf.writestr("META-INF/neoforge.mods.toml", neo_toml)
    else:
        with zipfile.ZipFile(out_jar, "w", zipfile.ZIP_DEFLATED) as zf:
            for fp in sorted(datapack_dir.rglob("*")):
                if fp.is_file():
                    zf.write(fp, fp.relative_to(datapack_dir))
            zf.writestr("fabric.mod.json", fabric_json)
            zf.writestr("META-INF/mods.toml", mods_toml)
            zf.writestr("META-INF/neoforge.mods.toml", neo_toml)


# ============================================================================
# 3. COMMON LOOT / ENTITY HELPERS
# ============================================================================

MOB_HEAD_CONFIG = {
    "zombie":           {"item": "minecraft:zombie_head",           "chance": 0.10, "looting": 0.03},
    "skeleton":         {"item": "minecraft:skeleton_skull",        "chance": 0.10, "looting": 0.03},
    "wither_skeleton":  {"item": "minecraft:wither_skeleton_skull", "chance": 0.12, "looting": 0.03},
    "creeper":          {"item": "minecraft:creeper_head",          "chance": 0.10, "looting": 0.03},
    "piglin":           {"item": "minecraft:piglin_head",           "chance": 0.12, "looting": 0.03},
    "ender_dragon":     {"item": "minecraft:dragon_head",           "chance": 1.00, "looting": 0.00},
    "blaze":            {"profile": "MHF_Blaze",        "name": "Blaze Head",           "chance": 0.12, "looting": 0.03},
    "cave_spider":      {"profile": "MHF_CaveSpider",   "name": "Cave Spider Head",     "chance": 0.12, "looting": 0.03},
    "chicken":          {"profile": "MHF_Chicken",      "name": "Chicken Head",         "chance": 0.10, "looting": 0.03},
    "cow":              {"profile": "MHF_Cow",          "name": "Cow Head",             "chance": 0.10, "looting": 0.03},
    "enderman":         {"profile": "MHF_Enderman",     "name": "Enderman Head",        "chance": 0.12, "looting": 0.03},
    "ghast":            {"profile": "MHF_Ghast",        "name": "Ghast Head",           "chance": 0.20, "looting": 0.05},
    "iron_golem":       {"profile": "MHF_Golem",        "name": "Iron Golem Head",      "chance": 0.20, "looting": 0.05},
    "magma_cube":       {"profile": "MHF_LavaSlime",    "name": "Magma Cube Head",      "chance": 0.12, "looting": 0.03},
    "mooshroom":        {"profile": "MHF_MushroomCow",  "name": "Mooshroom Head",       "chance": 0.15, "looting": 0.04},
    "ocelot":           {"profile": "MHF_Ocelot",       "name": "Ocelot Head",          "chance": 0.15, "looting": 0.04},
    "pig":              {"profile": "MHF_Pig",          "name": "Pig Head",             "chance": 0.10, "looting": 0.03},
    "sheep":            {"profile": "MHF_Sheep",        "name": "Sheep Head",           "chance": 0.10, "looting": 0.03},
    "slime":            {"profile": "MHF_Slime",        "name": "Slime Head",           "chance": 0.10, "looting": 0.03},
    "spider":           {"profile": "MHF_Spider",       "name": "Spider Head",          "chance": 0.10, "looting": 0.03},
    "squid":            {"profile": "MHF_Squid",        "name": "Squid Head",           "chance": 0.10, "looting": 0.03},
    "villager":         {"profile": "MHF_Villager",     "name": "Villager Head",        "chance": 0.15, "looting": 0.04},
    "zombified_piglin": {"profile": "MHF_PigZombie",    "name": "Zombified Piglin Head","chance": 0.10, "looting": 0.03},
    "guardian":         {"profile": "MHF_Guardian",     "name": "Guardian Head",        "chance": 0.20, "looting": 0.05},
    "witch":            {"profile": "MHF_Witch",        "name": "Witch Head",           "chance": 0.15, "looting": 0.04},
    "wither":           {"profile": "MHF_Wither",       "name": "Wither Head",          "chance": 1.00, "looting": 0.00},
}

CLASSIC_PASSIVE_MOBS = {
    "cow", "chicken", "pig", "sheep", "rabbit", "horse", "donkey", "mule", "wolf", "cat",
    "fox", "bee", "goat", "frog", "turtle", "squid", "glow_squid", "cod", "salmon",
    "pufferfish", "tropical_fish", "axolotl", "camel", "armadillo", "sniffer", "mooshroom",
    "llama", "panda", "polar_bear", "ocelot", "parrot", "bat", "strider", "allay",
    "villager", "wandering_trader", "iron_golem", "snow_golem", "happy_ghast", "copper_golem",
    "nautilus",
}

RARE_ELITE_MOBS = {
    "warden", "elder_guardian", "evoker", "ravager", "piglin_brute", "wither_skeleton",
    "ender_dragon", "wither", "zombie_villager", "skeleton_horse", "zombie_horse",
    "trader_llama", "tadpole", "vex", "zombie_nautilus",
}


def get_egg_chance(mob: str) -> tuple[float, float]:
    if mob in CLASSIC_PASSIVE_MOBS:
        return (0.12, 0.03)
    if mob in RARE_ELITE_MOBS:
        return (0.03, 0.01)
    return (0.06, 0.02)


def make_chance_condition(chance: float, looting: float, modern_121: bool) -> dict:
    if modern_121:
        return {
            "condition": "minecraft:random_chance_with_enchanted_bonus",
            "enchanted_chance": {
                "type": "minecraft:linear",
                "base": round(chance + looting, 4),
                "per_level_above_first": looting,
            },
            "enchantment": "minecraft:looting",
            "unenchanted_chance": chance,
        }
    return {"condition": "minecraft:random_chance_with_looting", "chance": chance, "looting_multiplier": looting}


def make_head_pool(mob: str, modern_121: bool, use_components: bool) -> dict | None:
    if mob not in MOB_HEAD_CONFIG:
        return None
    cfg = MOB_HEAD_CONFIG[mob]
    conds = [{"condition": "minecraft:killed_by_player"}]
    if cfg["chance"] < 1.0:
        conds.append(make_chance_condition(cfg["chance"], cfg["looting"], modern_121))
    if "item" in cfg:
        entry = {"type": "minecraft:item", "name": cfg["item"]}
    else:
        prof, label = cfg["profile"], cfg["name"]
        if use_components:
            entry = {
                "type": "minecraft:item",
                "name": "minecraft:player_head",
                "functions": [
                    {"function": "minecraft:set_components", "components": {"minecraft:profile": {"name": prof}}},
                    {"function": "minecraft:set_name", "name": {"text": label, "italic": False}, "target": "item_name"},
                ],
            }
        else:
            entry = {
                "type": "minecraft:item",
                "name": "minecraft:player_head",
                "functions": [{
                    "function": "minecraft:set_nbt",
                    "tag": json.dumps({"SkullOwner": prof, "display": {"Name": json.dumps({"text": label, "italic": False})}}),
                }],
            }
    return {"conditions": conds, "entries": [entry], "rolls": 1.0}


def make_egg_pool(mob: str, modern_121: bool) -> dict:
    chance, looting = get_egg_chance(mob)
    return {
        "conditions": [
            {"condition": "minecraft:killed_by_player"},
            make_chance_condition(chance, looting, modern_121),
        ],
        "entries": [{"type": "minecraft:item", "name": f"minecraft:{mob}_spawn_egg"}],
        "rolls": 1.0,
    }


def get_jar_entities_and_eggs(jar_path: Path, singular: bool) -> tuple[dict[str, dict], set[str]]:
    lt_prefix = "data/minecraft/loot_table/entities/" if singular else "data/minecraft/loot_tables/entities/"
    entities, eggs = {}, set()
    with zipfile.ZipFile(jar_path, "r") as z:
        for n in z.namelist():
            if n.startswith(lt_prefix) and n.endswith(".json") and "/" not in n[len(lt_prefix):]:
                entities[n[len(lt_prefix):-5]] = json.loads(z.read(n).decode("utf-8"))
            elif (n.startswith("assets/minecraft/models/item/") or n.startswith("assets/minecraft/items/")) and n.endswith("_spawn_egg.json"):
                eggs.add(n.split("/")[-1][:-len("_spawn_egg.json")])
    return entities, eggs


def write_loot_overrides(out_dir: Path, jar_path: Path, singular: bool, modern_121: bool, use_components: bool, include_heads: bool, include_eggs: bool):
    lt_folder = "loot_table" if singular else "loot_tables"
    entities, eggs = get_jar_entities_and_eggs(jar_path, singular=singular)
    for mob, orig_lt in entities.items():
        extra = []
        if include_heads:
            hp = make_head_pool(mob, modern_121, use_components)
            if hp:
                extra.append(hp)
        if include_eggs and mob in eggs:
            extra.append(make_egg_pool(mob, modern_121))
        if not extra:
            continue
        new_lt = json.loads(json.dumps(orig_lt))
        new_lt.setdefault("pools", []).extend(extra)
        write_json(out_dir / "data" / "minecraft" / lt_folder / "entities" / f"{mob}.json", new_lt)


# ============================================================================
# 4. DATAPACK DEFINITIONS
# ============================================================================

def add_load_tick_tags(base: Path, singular: bool, ns: str, has_tick: bool = True):
    tag_fn = "tags/function" if singular else "tags/functions"
    write_json(base / "data" / "minecraft" / tag_fn / "load.json", {"values": [f"{ns}:load"]})
    if has_tick:
        write_json(base / "data" / "minecraft" / tag_fn / "tick.json", {"values": [f"{ns}:tick"]})


def add_toggle_header(ns: str, display: str, extra_load: str = "", extra_enable: str = "", extra_disable: str = "") -> dict[str, str]:
    return {
        "load": f"""
scoreboard objectives add {ns}.cfg dummy
execute unless score #enabled {ns}.cfg matches 0..1 run scoreboard players set #enabled {ns}.cfg 1
{extra_load}
tellraw @a {{"text":"[{display}] Loaded! Use /function {ns}:disable or /function {ns}:enable","color":"aqua"}}
""",
        "enable": f"""
scoreboard objectives add {ns}.cfg dummy
scoreboard players set #enabled {ns}.cfg 1
{extra_enable}
tellraw @a {{"text":"[{display}] Enabled.","color":"green"}}
""",
        "disable": f"""
scoreboard objectives add {ns}.cfg dummy
scoreboard players set #enabled {ns}.cfg 0
{extra_disable}
tellraw @a {{"text":"[{display}] Disabled.","color":"yellow"}}
""",
        "status": f"""
execute if score #enabled {ns}.cfg matches 1 run tellraw @s {{"text":"[{display}] Status: ENABLED","color":"green"}}
execute if score #enabled {ns}.cfg matches 0 run tellraw @s {{"text":"[{display}] Status: DISABLED","color":"yellow"}}
""",
    }


def write_fns(base: Path, singular: bool, ns: str, fns: dict[str, str]):
    fn_dir = "function" if singular else "functions"
    for name, body in fns.items():
        write_text(base / "data" / ns / fn_dir / f"{name}.mcfunction", body)


def build_nophantoms(base: Path, singular: bool, ver_mode: str):
    ns = "extranophantoms"
    rule = "spawn_phantoms" if ver_mode == "1.21.11+" else "doInsomnia"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    write_fns(base, singular, ns, {
        "load": f"""
scoreboard objectives add {ns}.cfg dummy
scoreboard objectives add {ns}.egg minecraft.used:minecraft.phantom_spawn_egg
execute unless score #enabled {ns}.cfg matches 0..1 run scoreboard players set #enabled {ns}.cfg 1
execute if score #enabled {ns}.cfg matches 1 run gamerule {rule} false
tellraw @a {{"text":"[ExtraNoPhantoms] Loaded! Phantoms are disabled. Use /function {ns}:enable to re-enable.","color":"green"}}
""",
        "tick": f"""
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:phantom] run tp @s 0 -1000 0
execute if score #enabled {ns}.cfg matches 1 as @a[scores={{{ns}.egg=1..}}] run function {ns}:blocked_msg
scoreboard players reset @a {ns}.egg
""",
        "blocked_msg": f'tellraw @s {{"text":"[ExtraNoPhantoms] Phantoms are currently disabled! Use /function {ns}:enable to re-enable them.","color":"red"}}',
        "disable": f"""
scoreboard objectives add {ns}.cfg dummy
scoreboard players set #enabled {ns}.cfg 1
gamerule {rule} false
tp @e[type=minecraft:phantom] 0 -1000 0
tellraw @a {{"text":"[ExtraNoPhantoms] Phantoms disabled (natural & manual spawning blocked).","color":"green"}}
""",
        "enable": f"""
scoreboard objectives add {ns}.cfg dummy
scoreboard players set #enabled {ns}.cfg 0
gamerule {rule} true
tellraw @a {{"text":"[ExtraNoPhantoms] Phantoms re-enabled.","color":"yellow"}}
""",
        "status": f"""
execute if score #enabled {ns}.cfg matches 1 run tellraw @s {{"text":"[ExtraNoPhantoms] Status: PHANTOMS DISABLED","color":"green"}}
execute if score #enabled {ns}.cfg matches 0 run tellraw @s {{"text":"[ExtraNoPhantoms] Status: PHANTOMS ENABLED","color":"yellow"}}
""",
    })


def build_antimobgrief(base: Path, singular: bool, ver_mode: str):
    """Prevents all mob griefing + includes optional Phantom disabling (OFF by default) with /function extraantimobgrief:settings."""
    ns = "extraantimobgrief"
    rule = "spawn_phantoms" if ver_mode == "1.21.11+" else "doInsomnia"
    tag_blk = "tags/block" if singular else "tags/blocks"
    write_json(base / "data" / "minecraft" / tag_blk / "enderman_holdable.json", {"replace": True, "values": []})
    add_load_tick_tags(base, singular, ns, has_tick=True)

    fns = {
        "load": f"""
scoreboard objectives add {ns}.cfg dummy
scoreboard objectives add {ns}.egg minecraft.used:minecraft.phantom_spawn_egg
execute unless score #enabled {ns}.cfg matches 0..1 run scoreboard players set #enabled {ns}.cfg 1
execute unless score #phantoms_off {ns}.cfg matches 0..1 run scoreboard players set #phantoms_off {ns}.cfg 0
execute if score #phantoms_off {ns}.cfg matches 1 run gamerule {rule} false
tellraw @a {{"text":"[ExtraAntiMobGrief] Loaded! Use /function {ns}:settings to configure.","color":"aqua"}}
""",
        "tick": f"""
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:creeper,tag=!amg.ok] run data modify entity @s ExplosionRadius set value 0b
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:creeper,tag=!amg.ok] run tag @s add amg.ok
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:fireball,tag=!amg.ok] run data modify entity @s ExplosionPower set value 0b
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:fireball,tag=!amg.ok] run tag @s add amg.ok
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:wither_skull,tag=!amg.ok] run data modify entity @s ExplosionPower set value 0b
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:wither_skull,tag=!amg.ok] run tag @s add amg.ok
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:zombie,tag=!amg.ok] run data modify entity @s CanBreakDoors set value 0b
execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:zombie,tag=!amg.ok] run tag @s add amg.ok
{f"execute if score #enabled {ns}.cfg matches 1 as @e[type=minecraft:creeper,nbt={{Fuse:1s}},tag=!amg.hurt] at @s run function {ns}:creeper_hurt" if ver_mode != "1.16" else ""}
execute if score #phantoms_off {ns}.cfg matches 1 as @e[type=minecraft:phantom] run tp @s 0 -1000 0
execute if score #phantoms_off {ns}.cfg matches 1 as @a[scores={{{ns}.egg=1..}}] run tellraw @s {{"text":"[ExtraAntiMobGrief] Phantoms are currently disabled!","color":"red"}}
scoreboard players reset @a {ns}.egg
""",
        "settings": f"""
tellraw @s {{"text":"=== ExtraAntiMobGrief Settings ===","color":"gold","bold":true}}
execute if score #enabled {ns}.cfg matches 1 run tellraw @s ["",{{"text":"- Mob Grief Protection: "}},{{"text":"[ON] ","color":"green"}},{{"text":"[Click to Disable]","color":"gray","click_event":{{"action":"run_command","command":"/function {ns}:disable"}}}}]
execute if score #enabled {ns}.cfg matches 0 run tellraw @s ["",{{"text":"- Mob Grief Protection: "}},{{"text":"[OFF] ","color":"red"}},{{"text":"[Click to Enable]","color":"gray","click_event":{{"action":"run_command","command":"/function {ns}:enable"}}}}]
execute if score #phantoms_off {ns}.cfg matches 1 run tellraw @s ["",{{"text":"- Disable Phantoms: "}},{{"text":"[ON] ","color":"green"}},{{"text":"[Click to Allow Phantoms]","color":"gray","click_event":{{"action":"run_command","command":"/function {ns}:phantoms_off"}}}}]
execute if score #phantoms_off {ns}.cfg matches 0 run tellraw @s ["",{{"text":"- Disable Phantoms: "}},{{"text":"[OFF] ","color":"yellow"}},{{"text":"[Click to Block Phantoms]","color":"gray","click_event":{{"action":"run_command","command":"/function {ns}:phantoms_on"}}}}]
""" if ver_mode in ("1.21.5+", "1.21.11+") else f"""
tellraw @s {{"text":"=== ExtraAntiMobGrief Settings ===","color":"gold","bold":true}}
execute if score #enabled {ns}.cfg matches 1 run tellraw @s ["",{{"text":"- Mob Grief Protection: "}},{{"text":"[ON] ","color":"green"}},{{"text":"[Click to Disable]","color":"gray","clickEvent":{{"action":"run_command","value":"/function {ns}:disable"}}}}]
execute if score #enabled {ns}.cfg matches 0 run tellraw @s ["",{{"text":"- Mob Grief Protection: "}},{{"text":"[OFF] ","color":"red"}},{{"text":"[Click to Enable]","color":"gray","clickEvent":{{"action":"run_command","value":"/function {ns}:enable"}}}}]
execute if score #phantoms_off {ns}.cfg matches 1 run tellraw @s ["",{{"text":"- Disable Phantoms: "}},{{"text":"[ON] ","color":"green"}},{{"text":"[Click to Allow Phantoms]","color":"gray","clickEvent":{{"action":"run_command","value":"/function {ns}:phantoms_off"}}}}]
execute if score #phantoms_off {ns}.cfg matches 0 run tellraw @s ["",{{"text":"- Disable Phantoms: "}},{{"text":"[OFF] ","color":"yellow"}},{{"text":"[Click to Block Phantoms]","color":"gray","clickEvent":{{"action":"run_command","value":"/function {ns}:phantoms_on"}}}}]
""",
        "phantoms_on": f"""
scoreboard players set #phantoms_off {ns}.cfg 1
gamerule {rule} false
tp @e[type=minecraft:phantom] 0 -1000 0
tellraw @a {{"text":"[ExtraAntiMobGrief] Phantoms are now DISABLED.","color":"green"}}
""",
        "phantoms_off": f"""
scoreboard players set #phantoms_off {ns}.cfg 0
gamerule {rule} true
tellraw @a {{"text":"[ExtraAntiMobGrief] Phantoms are now ALLOWED (default).","color":"yellow"}}
""",
        "enable": f"scoreboard players set #enabled {ns}.cfg 1\ntellraw @a {{\"text\":\"[ExtraAntiMobGrief] Enabled.\",\"color\":\"green\"}}",
        "disable": f"scoreboard players set #enabled {ns}.cfg 0\ntellraw @a {{\"text\":\"[ExtraAntiMobGrief] Disabled.\",\"color\":\"yellow\"}}",
        "status": f"function {ns}:settings",
    }
    if ver_mode != "1.16":
        fns["creeper_hurt"] = """
tag @s add amg.hurt
damage @e[distance=..4.5,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:creeper] 10 minecraft:explosion by @s
"""
    write_fns(base, singular, ns, fns)


def build_oldpvp(base: Path, singular: bool, ver_mode: str):
    ns = "extraoldpvp"
    attr = "minecraft:attack_speed" if ver_mode in ("1.21.2+", "1.21.5+", "1.21.11+") else "minecraft:generic.attack_speed"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    fns = add_toggle_header(ns, "ExtraOldPvP", extra_disable=f"execute as @a run attribute @s {attr} base set 4.0")
    fns["tick"] = f"execute if score #enabled {ns}.cfg matches 1 as @a run attribute @s {attr} base set 1024.0"
    write_fns(base, singular, ns, fns)


def build_worldheight(base: Path, singular: bool, ver_mode: str):
    ns = "extraworldheight"
    jar = JAR_262 if ver_mode in ("1.21.5+", "1.21.11+") else (JAR_1214 if ver_mode == "1.21.2+" else JAR_1201)
    with zipfile.ZipFile(jar, "r") as z:
        for dt_name in ("overworld.json", "overworld_caves.json"):
            p = f"data/minecraft/dimension_type/{dt_name}"
            if p in z.namelist():
                dt = json.loads(z.read(p).decode("utf-8"))
                dt["min_y"] = -2032
                dt["height"] = 4064
                dt["logical_height"] = 4064
                write_json(base / "data" / "minecraft" / "dimension_type" / dt_name, dt)

    add_load_tick_tags(base, singular, ns, has_tick=False)
    fns = add_toggle_header(ns, "ExtraWorldHeight")
    if ver_mode not in ("1.16", "1.20.2"):
        r_attr = "minecraft:block_interaction_range" if ver_mode in ("1.21.2+", "1.21.5+", "1.21.11+") else "minecraft:player.block_interaction_range"
        fns["reach_default"] = f"execute as @a run attribute @s {r_attr} base set 4.5\ntellraw @a {{\"text\":\"[ExtraWorldHeight] Block reach reset to 4.5 blocks.\",\"color\":\"yellow\"}}"
        fns["reach_8"]       = f"execute as @a run attribute @s {r_attr} base set 8.0\ntellraw @a {{\"text\":\"[ExtraWorldHeight] Block reach set to 8 blocks.\",\"color\":\"green\"}}"
        fns["reach_12"]      = f"execute as @a run attribute @s {r_attr} base set 12.0\ntellraw @a {{\"text\":\"[ExtraWorldHeight] Block reach set to 12 blocks.\",\"color\":\"green\"}}"
        fns["reach_20"]      = f"execute as @a run attribute @s {r_attr} base set 20.0\ntellraw @a {{\"text\":\"[ExtraWorldHeight] Block reach set to 20 blocks.\",\"color\":\"green\"}}"
    write_fns(base, singular, ns, fns)


def build_stackunlocker(base: Path, singular: bool, ver_mode: str):
    ns = "extrastackunlocker"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    fns = add_toggle_header(ns, "ExtraStackUnlocker", extra_load=f"execute unless score #max {ns}.cfg matches 1..99 run scoreboard players set #max {ns}.cfg 64")

    if ver_mode in ("1.20.5+", "1.21+", "1.21.2+", "1.21.5+", "1.21.11+"):
        im_dir = "item_modifier" if singular else "item_modifiers"
        tag_item = "tags/item" if singular else "tags/items"
        stackable_items = [
            "minecraft:ender_pearl", "minecraft:snowball", "minecraft:egg",
            "minecraft:potion", "minecraft:splash_potion", "minecraft:lingering_potion",
            "minecraft:totem_of_undying", "minecraft:enchanted_book", "minecraft:saddle",
            "minecraft:bucket", "minecraft:water_bucket", "minecraft:lava_bucket",
            "minecraft:honey_bottle", "minecraft:cake", "minecraft:armor_stand",
            "minecraft:oak_sign", "minecraft:oak_boat", "minecraft:minecart",
        ]
        write_json(base / "data" / ns / tag_item / "unlockable.json", {"values": stackable_items})
        for sz in (16, 64, 99):
            write_json(base / "data" / ns / im_dir / f"set_{sz}.json", {
                "function": "minecraft:set_components",
                "components": {"minecraft:max_stack_size": sz},
            })
            fns[f"set_{sz}"] = f'scoreboard players set #max {ns}.cfg {sz}\ntellraw @a {{"text":"[ExtraStackUnlocker] Max stack size set to {sz} (Vanilla max: 99).","color":"green"}}'
            fns[f"apply_hotbar_{sz}"] = "\n".join(
                f"execute if items entity @s hotbar.{slot} #{ns}:unlockable run item modify entity @s hotbar.{slot} {ns}:set_{sz}"
                for slot in range(9)
            )
        fns["tick"] = "\n".join(
            [f"execute if score #enabled {ns}.cfg matches 1 if score #max {ns}.cfg matches {sz} as @a if items entity @s hotbar.* #{ns}:unlockable run function {ns}:apply_hotbar_{sz}" for sz in (16, 64, 99)]
            + [f"execute if score #enabled {ns}.cfg matches 1 if score #max {ns}.cfg matches {sz} as @a if items entity @s weapon.offhand #{ns}:unlockable run item modify entity @s weapon.offhand {ns}:set_{sz}" for sz in (16, 64, 99)]
        )
    else:
        fns["tick"] = ""
    write_fns(base, singular, ns, fns)


def build_mobhealthbar(base: Path, singular: bool, ver_mode: str):
    """Display heart emojis ❤ matching mob HP above its head when hit, restoring cleanly after 5s."""
    ns = "extramobhealthbar"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    fns = add_toggle_header(ns, "ExtraMobHealthBar", extra_load=f"scoreboard objectives add {ns}.timer dummy\nscoreboard objectives add {ns}.hp dummy")
    is_compound = ver_mode in ("1.21.5+", "1.21.11+")

    def set_hearts(hearts_str: str, color: str) -> str:
        if is_compound:
            return f'data modify entity @s CustomName set value {{text:"{hearts_str}",color:"{color}"}}'
        return f'data modify entity @s CustomName set value \'{{"text":"{hearts_str}","color":"{color}"}}\''

    # HurtTime:10s fires right when damaged (also check HurtTime:9s in case of tick alignment!)
    fns["tick"] = f"""
execute if score #enabled {ns}.cfg matches 1 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:armor_stand,type=!minecraft:arrow,nbt={{HurtTime:10s}}] unless entity @s[tag=!{ns}.tagged,nbt={{CustomName:{{}}}}] run function {ns}:on_hit
execute if score #enabled {ns}.cfg matches 1 as @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:armor_stand,type=!minecraft:arrow,nbt={{HurtTime:9s}}] unless entity @s[tag=!{ns}.tagged,nbt={{CustomName:{{}}}}] run function {ns}:on_hit
execute as @e[tag={ns}.tagged] run scoreboard players remove @s {ns}.timer 1
execute as @e[tag={ns}.tagged,scores={{{ns}.timer=..0}}] run function {ns}:clear_name
"""
    heart_lines = [
        f"tag @s add {ns}.tagged",
        f"scoreboard players set @s {ns}.timer 100",
        f"execute store result score @s {ns}.hp run data get entity @s Health 1",
    ]
    for h_count in range(1, 11):
        lo = (h_count - 1) * 2 + 1
        hi = h_count * 2
        hearts = "\u2764" * h_count
        color = "red" if h_count <= 3 else ("gold" if h_count <= 6 else "green")
        heart_lines.append(f"execute if score @s {ns}.hp matches {lo}..{hi} run {set_hearts(hearts, color)}")
    max_hearts_str = "\u2764" * 10 + "+"
    heart_lines.append(f"execute if score @s {ns}.hp matches 21.. run {set_hearts(max_hearts_str, 'dark_red')}")
    heart_lines.append("data modify entity @s CustomNameVisible set value 1b")

    fns["on_hit"] = "\n".join(heart_lines)
    fns["clear_name"] = f"""
tag @s remove {ns}.tagged
data remove entity @s CustomName
data modify entity @s CustomNameVisible set value 0b
"""
    write_fns(base, singular, ns, fns)


def build_multitool(base: Path, singular: bool, ver_mode: str):
    """Fixed Multitool: works in 1.20.5 - 26.2+, transforms into Pickaxe/Axe/Shovel/Hoe/Sword (with fallback & preserved enchants/durability + pretty name & lore)."""
    ns = "extramultitool"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    fns = add_toggle_header(
        ns, "ExtraMultitool",
        extra_load=f"scoreboard objectives add {ns}.hit minecraft.custom:minecraft.damage_dealt\nscoreboard objectives add {ns}.combat dummy",
    )

    tiers = ("stone", "iron", "diamond", "netherite")
    is_new_comp = ver_mode in ("1.21.5+", "1.21.11+")
    # In 1.21.5+, ArmorStand uses `equipment.mainhand`; in 1.20.5-1.21.4, it uses `HandItems[0]`!
    as_hand_path = "equipment.mainhand" if is_new_comp else "HandItems[0]"

    if ver_mode in ("1.20.5+", "1.21+", "1.21.2+", "1.21.5+", "1.21.11+"):
        for t in tiers:
            title_t = t.capitalize()
            if is_new_comp:
                give_cmd = (
                    f'give @s minecraft:{t}_pickaxe['
                    f'minecraft:custom_name={{text:"\u2726 OmniTool [{title_t}] \u2726",color:"aqua",bold:true,italic:false}},'
                    f'minecraft:lore=[{{text:"Auto-adapts to blocks & mobs",color:"gray",italic:false}},'
                    f'{{text:"Pickaxe | Axe | Shovel | Hoe | Sword",color:"gold",italic:false}},'
                    f'{{text:"Keeps durability & enchantments",color:"green",italic:false}}],'
                    f'minecraft:custom_data={{extra_multitool:"{t}"}}] 1'
                )
            else:
                give_cmd = (
                    f"give @s minecraft:{t}_pickaxe["
                    f"minecraft:custom_name='{{\"text\":\"\\u2726 OmniTool [{title_t}] \\u2726\",\"color\":\"aqua\",\"bold\":true,\"italic\":false}}',"
                    f"minecraft:lore=['{{\"text\":\"Auto-adapts to blocks & mobs\",\"color\":\"gray\",\"italic\":false}}',"
                    f"'{{\"text\":\"Pickaxe | Axe | Shovel | Hoe | Sword\",\"color\":\"gold\",\"italic\":false}}',"
                    f"'{{\"text\":\"Keeps durability & enchantments\",\"color\":\"green\",\"italic\":false}}'],"
                    f"minecraft:custom_data={{extra_multitool:\"{t}\"}}] 1"
                )
            fns[f"give_{t}"] = give_cmd

        # Tick: check combat damage_dealt -> keep sword briefly (2s = 40 ticks) OR raycast block/mob
        tick_lines = [
            f"execute if score #enabled {ns}.cfg matches 1 as @a[scores={{{ns}.hit=1..}}] run scoreboard players set @s {ns}.combat 40",
            f"scoreboard players reset @a {ns}.hit",
            f"execute as @a[scores={{{ns}.combat=1..}}] run scoreboard players remove @s {ns}.combat 1",
        ]
        for t in tiers:
            tick_lines.append(
                f'execute if score #enabled {ns}.cfg matches 1 as @a if items entity @s weapon.mainhand *[minecraft:custom_data~{{extra_multitool:"{t}"}}] at @s anchored eyes run function {ns}:ray_start_{t}'
            )
        fns["tick"] = "\n".join(tick_lines)

        for t in tiers:
            fns[f"ray_start_{t}"] = f"""
scoreboard players set #steps {ns}.cfg 11
scoreboard players set #found {ns}.cfg 0
execute if score @s {ns}.combat matches 1.. run function {ns}:force_sword_{t}
execute if score #found {ns}.cfg matches 0 positioned ^ ^ ^0.45 run function {ns}:ray_{t}
"""
            fns[f"force_sword_{t}"] = f"""
scoreboard players set #found {ns}.cfg 1
execute unless items entity @s weapon.mainhand minecraft:{t}_sword run function {ns}:swap_{t}_sword
"""
            fns[f"ray_{t}"] = f"""
execute if entity @e[type=!minecraft:player,type=!minecraft:item,type=!minecraft:marker,type=!minecraft:armor_stand,type=!minecraft:experience_orb,distance=..1.1] run function {ns}:force_sword_{t}
execute if score #found {ns}.cfg matches 0 unless block ~ ~ ~ #minecraft:air run function {ns}:match_{t}
scoreboard players remove #steps {ns}.cfg 1
execute if score #found {ns}.cfg matches 0 if score #steps {ns}.cfg matches 1.. positioned ^ ^ ^0.45 run function {ns}:ray_{t}
"""
            # If block matches axe/shovel/hoe/pickaxe -> swap; if unknown block (neither of the 4) -> fallback to pickaxe!
            fns[f"match_{t}"] = f"""
scoreboard players set #found {ns}.cfg 1
scoreboard players set #matched {ns}.cfg 0
execute if block ~ ~ ~ #minecraft:mineable/axe run function {ns}:pick_axe_{t}
execute if score #matched {ns}.cfg matches 0 if block ~ ~ ~ #minecraft:mineable/shovel run function {ns}:pick_shovel_{t}
execute if score #matched {ns}.cfg matches 0 if block ~ ~ ~ #minecraft:mineable/hoe run function {ns}:pick_hoe_{t}
execute if score #matched {ns}.cfg matches 0 if block ~ ~ ~ #minecraft:mineable/pickaxe run function {ns}:pick_pickaxe_{t}
execute if score #matched {ns}.cfg matches 0 run function {ns}:pick_pickaxe_{t}
"""
            for kind in ("pickaxe", "axe", "shovel", "hoe"):
                fns[f"pick_{kind}_{t}"] = f"""
scoreboard players set #matched {ns}.cfg 1
execute unless items entity @s weapon.mainhand minecraft:{t}_{kind} run function {ns}:swap_{t}_{kind}
"""
            for kind in ("pickaxe", "axe", "shovel", "hoe", "sword"):
                fns[f"swap_{t}_{kind}"] = f"""
data modify storage {ns}:tmp item set from entity @s SelectedItem
data modify storage {ns}:tmp item.id set value "minecraft:{t}_{kind}"
summon minecraft:armor_stand ~ -1000 ~ {{Invisible:1b,NoGravity:1b,Tags:["{ns}.swapper"]}}
data modify entity @e[type=minecraft:armor_stand,tag={ns}.swapper,limit=1] {as_hand_path} set from storage {ns}:tmp item
item replace entity @s weapon.mainhand from entity @e[type=minecraft:armor_stand,tag={ns}.swapper,limit=1] weapon.mainhand
kill @e[type=minecraft:armor_stand,tag={ns}.swapper]
"""
    else:
        for t in tiers:
            fns[f"give_{t}"] = f'give @s minecraft:{t}_pickaxe{{extra_multitool:"{t}"}} 1'
        fns["tick"] = ""
    write_fns(base, singular, ns, fns)


def build_enderpocket(base: Path, singular: bool, ver_mode: str):
    """Non-placeable Ender Pocket item (styled as Ender Chest via item_model on warped_fungus_on_a_stick), NO block placed! Uses synced invisible-helper chest_minecart entity."""
    ns = "extraenderpocket"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    fns = add_toggle_header(ns, "ExtraEnderPocket", extra_load=f"scoreboard objectives add {ns}.use minecraft.used:minecraft.warped_fungus_on_a_stick\nscoreboard objectives add {ns}.pid dummy\nexecute unless score #nextid {ns}.pid matches 1.. run scoreboard players set #nextid {ns}.pid 1")

    if ver_mode in ("1.21.5+", "1.21.11+"):
        fns["give"] = (
            'give @s minecraft:warped_fungus_on_a_stick['
            'minecraft:item_model="minecraft:ender_chest",'
            'minecraft:custom_name={text:"Ender Pocket",color:"light_purple",bold:true,italic:false},'
            'minecraft:lore=[{text:"Right-click anywhere (Overworld, Nether, End)",color:"gray",italic:false},'
            '{text:"Cannot be placed as a block",color:"green",italic:false}],'
            'minecraft:custom_data={extra_enderpocket:1b}] 1'
        )
    elif ver_mode in ("1.21.2+",):
        fns["give"] = (
            'give @s minecraft:warped_fungus_on_a_stick['
            'minecraft:item_model="minecraft:ender_chest",'
            'minecraft:custom_name=\'{"text":"Ender Pocket","color":"light_purple","bold":true,"italic":false}\','
            'minecraft:custom_data={extra_enderpocket:1b}] 1'
        )
    elif ver_mode in ("1.20.5+", "1.21+"):
        fns["give"] = 'give @s minecraft:warped_fungus_on_a_stick[minecraft:custom_name=\'{"text":"Ender Pocket","color":"light_purple","italic":false}\',minecraft:custom_data={extra_enderpocket:1b}] 1'
    else:
        fns["give"] = 'give @s minecraft:warped_fungus_on_a_stick{extra_enderpocket:1b,display:{Name:\'{"text":"Ender Pocket","color":"light_purple","italic":false}\'}} 1'

    if ver_mode in ("1.20.5+", "1.21+", "1.21.2+", "1.21.5+", "1.21.11+"):
        fns["tick"] = f"""
execute as @a unless score @s {ns}.pid matches 1.. run function {ns}:assign_id
execute if score #enabled {ns}.cfg matches 1 as @a[scores={{{ns}.use=1..}}] if items entity @s weapon.mainhand *[minecraft:custom_data~{{extra_enderpocket:1b}}] at @s run function {ns}:spawn_pocket
scoreboard players reset @a {ns}.use
execute as @e[type=minecraft:chest_minecart,tag={ns}.pocket] at @s run function {ns}:sync_pocket
"""
        fns["assign_id"] = f"""
scoreboard players operation @s {ns}.pid = #nextid {ns}.pid
scoreboard players add #nextid {ns}.pid 1
"""
        # Summon non-block chest_minecart right in front of player (works in Nether/Overworld/End, never places any block!)
        name_tag = '{text:"Ender Pocket",color:"light_purple"}' if ver_mode in ("1.21.5+", "1.21.11+") else '\'{"text":"Ender Pocket","color":"light_purple"}\''
        fns["spawn_pocket"] = f"""
kill @e[type=minecraft:chest_minecart,tag={ns}.pocket,distance=..8]
summon minecraft:chest_minecart ^ ^1.2 ^1.3 {{NoGravity:1b,Invulnerable:1b,Silent:1b,CustomName:{name_tag},CustomNameVisible:1b,Tags:["{ns}.pocket"]}}
tellraw @s {{"text":"[ExtraEnderPocket] Pocket cart ready! Click it to open your Ender Pocket (auto-saves when you step away).","color":"light_purple"}}
"""
        fns["sync_pocket"] = f"""
data modify storage {ns}:data saved_items set from entity @s Items
execute unless entity @p[distance=..4.5] run kill @s
"""
    else:
        fns["tick"] = f"scoreboard players reset @a {ns}.use"
        fns["assign_id"] = ""
        fns["spawn_pocket"] = ""
        fns["sync_pocket"] = ""
    write_fns(base, singular, ns, fns)


def build_playerheaddrop(base: Path, singular: bool, ver_mode: str):
    ns = "extraplayerheaddrop"
    lt_dir = "loot_table" if singular else "loot_tables"
    write_json(base / "data" / "minecraft" / lt_dir / "entities" / "player.json", {
        "type": "minecraft:entity",
        "pools": [{
            "rolls": 1.0,
            "conditions": [{"condition": "minecraft:killed_by_player"}],
            "entries": [{
                "type": "minecraft:item",
                "name": "minecraft:player_head",
                "functions": [{"function": "minecraft:fill_player_head", "entity": "this"}],
            }],
        }],
    })
    add_load_tick_tags(base, singular, ns, has_tick=False)
    write_fns(base, singular, ns, add_toggle_header(ns, "ExtraPlayerHeadDrop"))


def build_deathban(base: Path, singular: bool, ver_mode: str):
    """Death ban with clean Title countdown (MM:SS) and Spectator lock at exact death block."""
    ns = "extradeathban"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    is_new_txt = ver_mode in ("1.21.5+", "1.21.11+")

    fns = {
        "load": f"""
scoreboard objectives add {ns}.cfg dummy
scoreboard objectives add {ns}.deaths deathCount
scoreboard objectives add {ns}.until dummy
scoreboard objectives add {ns}.rem dummy
scoreboard objectives add {ns}.min dummy
scoreboard objectives add {ns}.sec dummy
scoreboard objectives add {ns}.pid dummy
execute unless score #enabled {ns}.cfg matches 0..1 run scoreboard players set #enabled {ns}.cfg 1
execute unless score #duration {ns}.cfg matches 1.. run scoreboard players set #duration {ns}.cfg 36000
execute unless score #clock {ns}.cfg matches 0.. run scoreboard players set #clock {ns}.cfg 0
execute unless score #nextid {ns}.pid matches 1.. run scoreboard players set #nextid {ns}.pid 1
scoreboard players set #20 {ns}.cfg 20
scoreboard players set #60 {ns}.cfg 60
tellraw @a {{"text":"[ExtraDeathBan] Loaded! Default lockout: 30 minutes.","color":"red"}}
""",
        "tick": f"""
scoreboard players add #clock {ns}.cfg 1
execute as @a unless score @s {ns}.pid matches 1.. run function {ns}:assign_id
execute if score #enabled {ns}.cfg matches 1 as @a[tag=!{ns}.dead] at @s run function {ns}:track_pos
execute if score #enabled {ns}.cfg matches 1 as @a[scores={{{ns}.deaths=1..}}] run function {ns}:on_death
execute if score #enabled {ns}.cfg matches 1 as @a[tag={ns}.dead] run function {ns}:lock_tick
""",
        "assign_id": f"""
scoreboard players operation @s {ns}.pid = #nextid {ns}.pid
scoreboard players add #nextid {ns}.pid 1
summon minecraft:marker ~ ~ ~ {{Tags:["{ns}.anchor"]}}
scoreboard players operation @e[type=minecraft:marker,tag={ns}.anchor,limit=1,sort=nearest] {ns}.pid = @s {ns}.pid
""",
        "track_pos": f"""
execute as @e[type=minecraft:marker,tag={ns}.anchor] if score @s {ns}.pid = @p[distance=..10000] {ns}.pid run tp @s ~ ~ ~
""",
        "on_death": f"""
scoreboard players reset @s {ns}.deaths
scoreboard players operation @s {ns}.until = #clock {ns}.cfg
scoreboard players operation @s {ns}.until += #duration {ns}.cfg
tag @s add {ns}.dead
gamemode spectator @s
""",
        "lock_tick": f"""
gamemode spectator @s
scoreboard players operation @s {ns}.rem = @s {ns}.until
scoreboard players operation @s {ns}.rem -= #clock {ns}.cfg
execute if score @s {ns}.rem <= #0 {ns}.cfg run function {ns}:revive
execute if score @s {ns}.rem matches 1.. run function {ns}:lock_and_title
""",
        "lock_and_title": f"""
execute as @s at @s run function {ns}:tp_to_anchor
scoreboard players operation @s {ns}.sec = @s {ns}.rem
scoreboard players operation @s {ns}.sec /= #20 {ns}.cfg
scoreboard players operation @s {ns}.min = @s {ns}.sec
scoreboard players operation @s {ns}.min /= #60 {ns}.cfg
scoreboard players operation @s {ns}.sec %= #60 {ns}.cfg
title @s times 0 25 5
title @s title {{"text":"YOU DIED","color":"red","bold":true}}
title @s subtitle ["",{{"text":"Respawn in ","color":"gray"}},{{"score":{{"name":"@s","objective":"{ns}.min"}},"color":"gold"}},{{"text":"m ","color":"gold"}},{{"score":{{"name":"@s","objective":"{ns}.sec"}},"color":"gold"}},{{"text":"s","color":"gold"}}]
""",
        "tp_to_anchor": f"""
execute as @e[type=minecraft:marker,tag={ns}.anchor] if score @s {ns}.pid = @p {ns}.pid at @s run tp @p ~ ~ ~
""",
        "revive": f"""
tag @s remove {ns}.dead
gamemode survival @s
title @s clear
tellraw @s {{"text":"[ExtraDeathBan] Your death lockout has expired. Welcome back!","color":"green"}}
""",
        "set_30m": f"scoreboard players set #duration {ns}.cfg 36000\ntellraw @a {{\"text\":\"[ExtraDeathBan] Lockout set to 30 minutes.\",\"color\":\"aqua\"}}",
        "set_10m": f"scoreboard players set #duration {ns}.cfg 12000\ntellraw @a {{\"text\":\"[ExtraDeathBan] Lockout set to 10 minutes.\",\"color\":\"aqua\"}}",
        "set_5m":  f"scoreboard players set #duration {ns}.cfg 6000\ntellraw @a {{\"text\":\"[ExtraDeathBan] Lockout set to 5 minutes.\",\"color\":\"aqua\"}}",
        "unban_all": f"execute as @a[tag={ns}.dead] run function {ns}:revive",
        "disable": f"scoreboard players set #enabled {ns}.cfg 0\nexecute as @a[tag={ns}.dead] run function {ns}:revive\ntellraw @a {{\"text\":\"[ExtraDeathBan] Disabled.\",\"color\":\"yellow\"}}",
        "enable":  f"scoreboard players set #enabled {ns}.cfg 1\ntellraw @a {{\"text\":\"[ExtraDeathBan] Enabled.\",\"color\":\"green\"}}",
        "status":  f"execute if score #enabled {ns}.cfg matches 1 run tellraw @s {{\"text\":\"[ExtraDeathBan] Status: ENABLED\",\"color\":\"green\"}}\nexecute if score #enabled {ns}.cfg matches 0 run tellraw @s {{\"text\":\"[ExtraDeathBan] Status: DISABLED\",\"color\":\"yellow\"}}",
    }
    # Cleaner track_pos: store player's own marker link via closest anchor ONLY for that player's ID!
    fns["load"] += f"\nscoreboard players set #0 {ns}.cfg 0"
    fns["track_pos"] = f"""
scoreboard players operation #curid {ns}.pid = @s {ns}.pid
execute as @e[type=minecraft:marker,tag={ns}.anchor] if score @s {ns}.pid = #curid {ns}.pid run tp @s ~ ~ ~
"""
    fns["tp_to_anchor"] = f"""
scoreboard players operation #curid {ns}.pid = @s {ns}.pid
execute as @e[type=minecraft:marker,tag={ns}.anchor] if score @s {ns}.pid = #curid {ns}.pid at @s if entity @p[distance=0.4..] run tp @p ~ ~ ~
"""
    write_fns(base, singular, ns, fns)


def build_mineablespawner(base: Path, singular: bool, ver_mode: str):
    ns = "extramineablespawner"
    lt_dir = "loot_table" if singular else "loot_tables"

    if ver_mode in ("1.20.5+", "1.21+", "1.21.2+", "1.21.5+", "1.21.11+"):
        fn_copy = [{"function": "minecraft:copy_components", "source": "block_entity", "include": ["minecraft:block_entity_data"]}]
    else:
        fn_copy = [{"function": "minecraft:copy_nbt", "source": "block_entity", "ops": [{"source": "SpawnData", "target": "BlockEntityTag.SpawnData", "op": "replace"}]}]

    write_json(base / "data" / "minecraft" / lt_dir / "blocks" / "spawner.json", {
        "type": "minecraft:block",
        "pools": [{"rolls": 1.0, "entries": [{"type": "minecraft:item", "name": "minecraft:spawner", "functions": fn_copy}]}],
    })
    add_load_tick_tags(base, singular, ns, has_tick=False)
    write_fns(base, singular, ns, add_toggle_header(ns, "ExtraMineableSpawner"))


def build_sleepanytime(base: Path, singular: bool, ver_mode: str):
    """Sleep / pass a full day (24000 ticks) on bed click, even during daytime!"""
    ns = "extrasleepanytime"
    add_load_tick_tags(base, singular, ns, has_tick=True)
    rule = "players_sleeping_percentage" if ver_mode == "1.21.11+" else "playersSleepingPercentage"
    fns = add_toggle_header(ns, "ExtraSleepAnytime", extra_load=f"gamerule {rule} 0")

    if ver_mode in ("1.20.2", "1.20.5+", "1.21+", "1.21.2+", "1.21.5+", "1.21.11+"):
        adv_dir = "advancement" if singular else "advancements"
        write_json(base / "data" / ns / adv_dir / "click_bed.json", {
            "criteria": {
                "bed": {
                    "trigger": "minecraft:item_used_on_block",
                    "conditions": {
                        "location": [{"condition": "minecraft:location_check", "predicate": {"block": {"blocks": "#minecraft:beds"}}}]
                    },
                }
            },
            "rewards": {"function": f"{ns}:sleep_now"},
        })
        fns["sleep_now"] = f"""
advancement revoke @s only {ns}:click_bed
execute if score #enabled {ns}.cfg matches 1 run time add 24000
execute if score #enabled {ns}.cfg matches 1 run weather clear
execute if score #enabled {ns}.cfg matches 1 run tellraw @s {{"text":"[ExtraSleepAnytime] Slept! 1 full day passed (+24000 ticks).","color":"aqua"}}
"""
    fns["tick"] = ""
    write_fns(base, singular, ns, fns)


def build_nolocatebar(base: Path, singular: bool, ver_mode: str):
    ns = "extranolocatebar"
    rule = "locator_bar" if ver_mode == "1.21.11+" else "locatorBar"
    add_load_tick_tags(base, singular, ns, has_tick=False)
    is_supported = ver_mode in ("1.21.5+", "1.21.11+")
    cmd_off = f"gamerule {rule} false" if is_supported else ""
    cmd_on = f"gamerule {rule} true" if is_supported else ""
    write_fns(base, singular, ns, add_toggle_header(ns, "ExtraNoLocateBar", extra_load=cmd_off, extra_enable=cmd_off, extra_disable=cmd_on))


def build_craftrecipes(base: Path, singular: bool, ver_mode: str):
    """Complex endgame recipes unlocked directly in the Crafting Table recipe book + /function extracraftrecipes:list!"""
    ns = "extracraftrecipes"
    rec_dir = "recipe" if singular else "recipes"

    def item_ref(item_id: str):
        return item_id if ver_mode in ("1.21.2+", "1.21.5+", "1.21.11+") else {"item": item_id}

    def shaped(name: str, pattern: list[str], keys: dict[str, str], result_id: str, count: int = 1):
        res_key = "id" if ver_mode in ("1.20.5+", "1.21+", "1.21.2+", "1.21.5+", "1.21.11+") else "item"
        write_json(base / "data" / ns / rec_dir / f"{name}.json", {
            "type": "minecraft:crafting_shaped",
            "category": "misc",
            "pattern": pattern,
            "key": {k: item_ref(v) for k, v in keys.items()},
            "result": {res_key: result_id, "count": count},
        })

    shaped("elytra", ["PSP", "ENE", "MLM"], {"P": "minecraft:phantom_membrane", "S": "minecraft:shulker_shell", "E": "minecraft:end_rod", "N": "minecraft:nether_star", "M": "minecraft:diamond_block", "L": "minecraft:leather"}, "minecraft:elytra")
    shaped("trident", ["PPP", "DHD", " P "], {"P": "minecraft:prismarine_shard", "D": "minecraft:diamond_sword", "H": "minecraft:heart_of_the_sea"}, "minecraft:trident")
    shaped("totem_of_undying", ["GEG", "ENE", " G "], {"G": "minecraft:gold_block", "E": "minecraft:emerald_block", "N": "minecraft:nether_star"}, "minecraft:totem_of_undying")
    shaped("enchanted_golden_apple", ["GGG", "GAG", "GGG"], {"G": "minecraft:gold_block", "A": "minecraft:apple"}, "minecraft:enchanted_golden_apple")
    shaped("saddle", ["LLL", "I I", "S S"], {"L": "minecraft:leather", "I": "minecraft:iron_ingot", "S": "minecraft:string"}, "minecraft:saddle")
    shaped("name_tag", ["  I", " S ", "P  "], {"I": "minecraft:iron_ingot", "S": "minecraft:string", "P": "minecraft:paper"}, "minecraft:name_tag")
    shaped("bell", ["SSS", "GGG", "G G"], {"S": "minecraft:stick", "G": "minecraft:gold_ingot"}, "minecraft:bell")
    shaped("budding_amethyst", ["DAD", "ANA", "DAD"], {"D": "minecraft:diamond", "A": "minecraft:amethyst_block", "N": "minecraft:amethyst_shard"}, "minecraft:budding_amethyst")
    shaped("spawner", ["ICI", "CNC", "ICI"], {"I": "minecraft:iron_bars", "C": "minecraft:crying_obsidian", "N": "minecraft:nether_star"}, "minecraft:spawner")
    shaped("cobweb", ["S S", " L ", "S S"], {"S": "minecraft:string", "L": "minecraft:slime_ball"}, "minecraft:cobweb")
    shaped("reinforced_deepslate", ["DND", "NSN", "DND"], {"D": "minecraft:deepslate", "N": "minecraft:netherite_scrap", "S": "minecraft:sculk_catalyst"}, "minecraft:reinforced_deepslate")

    disc_catalysts = {
        "13": "minecraft:glowstone", "cat": "minecraft:emerald", "blocks": "minecraft:redstone_block",
        "chirp": "minecraft:blaze_powder", "far": "minecraft:ender_pearl", "mall": "minecraft:slime_block",
        "mellohi": "minecraft:ghast_tear", "stal": "minecraft:obsidian", "strad": "minecraft:quartz_block",
        "ward": "minecraft:spider_eye", "11": "minecraft:charcoal", "wait": "minecraft:lapis_block",
    }
    for disc, cat in disc_catalysts.items():
        shaped(f"music_disc_{disc}", ["DGD", "NCN", "DGD"], {"D": "minecraft:diamond", "G": "minecraft:gold_ingot", "N": "minecraft:note_block", "C": cat}, f"minecraft:music_disc_{disc}")

    add_load_tick_tags(base, singular, ns, has_tick=True)
    fns = add_toggle_header(
        ns, "ExtraCraftRecipes",
        extra_load=f"execute as @a run function {ns}:unlock_all",
        extra_enable=f"execute as @a run function {ns}:unlock_all",
        extra_disable=f"execute as @a run recipe take @s {ns}:*",
    )
    fns["tick"] = f"execute if score #enabled {ns}.cfg matches 1 as @a[tag=!{ns}.unlocked] run function {ns}:unlock_all"
    fns["unlock_all"] = f"""
recipe give @s {ns}:*
tag @s add {ns}.unlocked
"""
    fns["list"] = f"""
tellraw @s {{"text":"=== ExtraCraftRecipes (All unlocked in Crafting Book!) ===","color":"gold","bold":true}}
tellraw @s {{"text":"- Elytra: Phantom Membrane + Shulker Shell + End Rod + Nether Star + Diamond Block + Leather","color":"aqua"}}
tellraw @s {{"text":"- Trident: Prismarine Shards + 2 Diamond Swords + Heart of the Sea","color":"aqua"}}
tellraw @s {{"text":"- Totem of Undying: Gold Blocks + Emerald Blocks + Nether Star","color":"yellow"}}
tellraw @s {{"text":"- Enchanted Golden Apple: 8 Gold Blocks + Apple","color":"yellow"}}
tellraw @s {{"text":"- Spawner: Iron Bars + Crying Obsidian + Nether Star","color":"light_purple"}}
tellraw @s {{"text":"- Budding Amethyst, Reinforced Deepslate, Saddle, Name Tag, Bell, Cobweb, and 12 Music Discs!","color":"green"}}
"""
    fns["recipes"] = f"function {ns}:list"
    write_fns(base, singular, ns, fns)


def build_letterheads(base: Path, singular: bool, ver_mode: str):
    _build_letterheads_impl(base, singular, ver_mode, write_fns, add_load_tick_tags, add_toggle_header)


# ============================================================================
# 5. PACKAGE BUILDER
# ============================================================================

PACK_DEFS = [
    ("ExtraNoPhantoms", "extranophantoms", "pNoPhantoms", "phantom", (110, 175, 255),
     "Disables natural phantom spawning and blocks manual phantom spawns with an English chat warning.",
     build_nophantoms, True),
    ("ExtraAntiMobGrief", "extraantimobgrief", "pAntiMobGrief", "shield", (85, 220, 145),
     "Prevents all mobs from griefing blocks, with an optional Phantom toggle (disabled by default) in settings.",
     build_antimobgrief, True),
    ("ExtraMobHeads", "extramobheads", "pMobHeads", "head", (255, 195, 70),
     "Adds balanced head drop chances on mob kills, boosted by Looting while keeping all vanilla drops.",
     None, True),
    ("ExtraMobEggDrops", "extramobeggdrops", "pMobEggDrops", "egg", (100, 235, 210),
     "Adds rare official spawn egg drops for every mob in Minecraft when killed by a player.",
     None, True),
    ("ExtraOldPvP", "extraoldpvp", "pOldPvP", "sword", (255, 85, 95),
     "Restores 1.8-style spam-click PvP by removing the attack cooldown.",
     build_oldpvp, True),
    ("ExtraWorldHeight", "extraworldheight", "pWorldHeight", "height", (150, 190, 255),
     "Expands Overworld build height from Y=-2032 to Y=+2031 and adds configurable block reach commands.",
     build_worldheight, True),
    ("ExtraStackUnlocker", "extrastackunlocker", "pStackUnlocker", "stack", (255, 215, 95),
     "Unlocks stack sizes up to 64 or 99 for Ender Pearls, Potions, Enchanted Books, Totems, and more.",
     build_stackunlocker, True),
    ("ExtraMobHealthBar", "extramobhealthbar", "pMobHealthBar", "heart", (255, 75, 110),
     "Displays heart emojis above mobs when hit and restores normal state after 5 seconds.",
     build_mobhealthbar, True),
    ("ExtraMultitool", "extramultitool", "pMultitool", "tool", (95, 225, 255),
     "OmniTool in Stone, Iron, Diamond, and Netherite that auto-adapts to any block or mob while keeping enchants and durability.",
     build_multitool, True),
    ("ExtraEnderPocket", "extraenderpocket", "pEnderPocket", "ender", (215, 115, 255),
     "Non-placeable Ender Pocket item that opens portable Ender storage anywhere (including Nether and End).",
     build_enderpocket, True),
    ("ExtraPlayerHeadDrop", "extraplayerheaddrop", "pPlayerHeadDrop", "player", (245, 165, 115),
     "Drops the killed player's head with their skin in PvP combat.",
     build_playerheaddrop, True),
    ("ExtraDeathBan", "extradeathban", "pDeathBan", "ban", (235, 65, 65),
     "Locks out dead players at their exact death block in Spectator mode with a live countdown title (30 min default).",
     build_deathban, True),
    ("ExtraMineableSpawner", "extramineablespawner", "pMineableSpawner", "spawner", (145, 185, 225),
     "Allows mining Monster Spawners while keeping their mob type, with configurable pickaxe rules.",
     build_mineablespawner, True),
    ("ExtraSleepAnytime", "extrasleepanytime", "pSleepAnytime", "bed", (180, 145, 255),
     "Allows sleeping in a bed at any time, advancing a full day (+24000 ticks) even during daytime.",
     build_sleepanytime, True),
    ("ExtraNoLocateBar", "extranolocatebar", "pNoLocateBar", "locate", (180, 195, 215),
     "Disables the 1.21.6+ multiplayer Locator Bar by default.",
     build_nolocatebar, True),
    ("ExtraCraftRecipes", "extracraftrecipes", "pCraftRecipes", "craft", (255, 165, 60),
     "Adds 23 challenging endgame recipes unlocked directly in the Crafting Table recipe book.",
     build_craftrecipes, True),
    ("ExtraLetterHeads", "extraletterheads", "pLetterHeads", "letterheads", (255, 220, 95),
     "Gives decorative alphabet letters, numbers & symbol player heads across 52 Minecraft block themes.",
     build_letterheads, True),
]


PACK_VERSIONS = {
    "ExtraNoLocateBar":     {"legacy": None,                        "mod_min_mc": "1.21.6", "mod_fmt": 80},
    "ExtraStackUnlocker":   {"legacy": None,                        "mod_min_mc": "1.20.5", "mod_fmt": 41},
    "ExtraWorldHeight":     {"legacy": ("1.18-1.20.1", 8, 15),      "mod_min_mc": "1.20.2", "mod_fmt": 18},
    "ExtraMultitool":       {"legacy": ("1.17-1.20.1", 7, 15),      "mod_min_mc": "1.20.2", "mod_fmt": 18},
    "ExtraSleepAnytime":    {"legacy": ("1.17-1.20.1", 7, 15),      "mod_min_mc": "1.20.2", "mod_fmt": 18},
    "ExtraCraftRecipes":    {"legacy": ("1.19-1.20.1", 10, 15),     "mod_min_mc": "1.20.2", "mod_fmt": 18},
}


def get_pack_ver(name: str) -> dict:
    return PACK_VERSIONS.get(name, {"legacy": ("1.16-1.20.1", 5, 15), "mod_min_mc": "1.20.2", "mod_fmt": 18})


def make_readme_txt(name: str, ns: str, desc: str) -> str:
    extra = ""
    if name == "ExtraMobHeads":
        extra = "\nDrop Rates (Base -> Looting III):\n- Common Mobs: 10% -> 19%\n- Medium Mobs: 12-15% -> 21-27%\n- Rare Mobs: 20% -> 35%\n- Bosses: 100%\n"
    elif name == "ExtraMobEggDrops":
        extra = "\nSpawn Egg Drop Rates (Base -> Looting III):\n- Classic Passive / Farm Mobs: 12% -> 21%\n- Standard Hostile Mobs: 6% -> 12%\n- Rare / Elite Mobs: 3% -> 6%\n"
    elif name == "ExtraAntiMobGrief":
        extra = "\nSettings:\n- /function extraantimobgrief:settings (opens interactive settings menu, including Phantom toggle)\n"
    elif name == "ExtraCraftRecipes":
        extra = "\nRecipes:\n- Automatically unlocked in the Crafting Table recipe book!\n- /function extracraftrecipes:list\n"
    elif name == "ExtraMultitool":
        extra = "\nGive Commands:\n- /function extramultitool:give_stone\n- /function extramultitool:give_iron\n- /function extramultitool:give_diamond\n- /function extramultitool:give_netherite\n"
    elif name == "ExtraLetterHeads":
        extra = (
            "\nCommands:\n"
            "- /function extraletterheads:list         (Browse all 52 clickable themes)\n"
            "- /function extraletterheads:give_all     (Get themed Shulker Boxes with A-Z)\n"
            "- /function extraletterheads:give_tout    (Alias for give_all)\n"
            "- /function extraletterheads:theme/<name> (Get A-Z for a theme, e.g. oak, quartz, rainbow)\n"
            "- /function extraletterheads:letter/<a-z> (Get a letter across featured styles)\n"
            "- /function extraletterheads:char/<char>  (Get 0-9 or symbols across featured styles)\n"
            "- /function extraletterheads:<theme>/<char> (Give 1 specific head, e.g. oak/a, gold/star)\n"
        )
    pv = get_pack_ver(name)
    leg_line = f"- Legacy pack: Minecraft Java {pv['legacy'][0].replace('-', ' through ')}\n" if pv["legacy"] else ""
    return f"""{name}
{'=' * len(name)}

{desc}

Commands:
- /function {ns}:disable   (Disable the pack)
- /function {ns}:enable    (Enable the pack)
- /function {ns}:status    (Check current status)
{extra}
Compatibility:
- Modern pack: Minecraft Java {pv['mod_min_mc']} through 26.2+ (uses version overlays automatically)
{leg_line}"""


def build_single_pack(name: str, ns: str, plugin_name: str, sym: str, accent: tuple[int, int, int], desc: str, builder_fn):
    dp_dir = ROOT / name
    mod_dir = MODS_ROOT / name
    for d in (dp_dir / "versions", dp_dir / "builds", mod_dir):
        if d.exists():
            shutil.rmtree(d)

    icon = make_pictogram(sym, accent, 128)
    dp_dir.mkdir(parents=True, exist_ok=True)
    icon.save(dp_dir / "icon.png", format="PNG")
    mod_dir.mkdir(parents=True, exist_ok=True)
    icon.save(mod_dir / "icon.png", format="PNG")

    readme_txt = make_readme_txt(name, ns, desc)
    pv = get_pack_ver(name)

    v_old = dp_dir / "versions" / f"{name}-1.16-1.20.1"
    if name == "ExtraLetterHeads":
        old_zip = dp_dir / "builds" / f"{name}-1.16-1.20.1.zip"
        old_zip.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(old_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("pack.mcmeta", json.dumps({"pack": {"pack_format": 15, "supported_formats": {"min_inclusive": 5, "max_inclusive": 15}, "description": f"{name} (1.16 - 1.20.1)"}}, indent=2))
            zf.write(dp_dir / "icon.png", "pack.png")
            zf.writestr("readme.txt", readme_txt.lstrip("\n").rstrip() + "\n")
            write_letterheads_to_zip(zf, "", False, "1.16", include_load_tag=True)
        make_mod_jar(v_old, ns, name, desc, "[1.16.5,1.20.2)", mod_dir / f"{name}-Mod-1.16.5-1.20.1.jar", old_zip)

        mod_zip = dp_dir / "builds" / f"{name}-Modern-1.20.2+.zip"
        mcmeta_lh = {
            "pack": {
                "pack_format": 18,
                "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
                "min_format": 18,
                "max_format": 999,
                "description": f"{name} | Minecraft 1.20.2 - 26.2+",
            },
            "overlays": {
                "entries": [
                    {"directory": "overlay_1_20_5_to_1_20_6", "formats": {"min_inclusive": 41, "max_inclusive": 47}, "min_format": 41, "max_format": 47},
                    {"directory": "overlay_1_21_to_1_21_4",   "formats": {"min_inclusive": 48, "max_inclusive": 70}, "min_format": 48, "max_format": 70},
                    {"directory": "overlay_1_21_5_plus",      "formats": {"min_inclusive": 71, "max_inclusive": 999},"min_format": 71, "max_format": 999},
                ]
            },
        }
        with zipfile.ZipFile(mod_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("pack.mcmeta", json.dumps(mcmeta_lh, indent=2))
            zf.write(dp_dir / "icon.png", "pack.png")
            zf.writestr("readme.txt", readme_txt.lstrip("\n").rstrip() + "\n")
            write_letterheads_to_zip(zf, "", False, "1.20.2", include_load_tag=True)
            write_letterheads_to_zip(zf, "overlay_1_20_5_to_1_20_6", False, "1.20.5+", include_load_tag=True)
            write_letterheads_to_zip(zf, "overlay_1_21_to_1_21_4", True, "1.21+", include_load_tag=True)
            write_letterheads_to_zip(zf, "overlay_1_21_5_plus", True, "1.21.5+", include_load_tag=True)
        make_mod_jar(v_old, ns, name, desc, "[1.20.2,)", mod_dir / f"{name}-Mod-1.20.2+.jar", mod_zip)
        print(f"Built {name} (datapack + mod via fast ZIP)")
        return

    if pv["legacy"]:
        leg_label, leg_min, leg_max = pv["legacy"]
        v_leg = dp_dir / "versions" / f"{name}-{leg_label}"
        write_json(v_leg / "pack.mcmeta", {"pack": {"pack_format": leg_max, "supported_formats": {"min_inclusive": leg_min, "max_inclusive": leg_max}, "description": f"{name} ({leg_label.replace('-', ' - ')})"}})
        icon.save(v_leg / "pack.png", format="PNG")
        write_text(v_leg / "readme.txt", readme_txt)
        if name == "ExtraMobHeads":
            write_loot_overrides(v_leg, JAR_1201, False, False, False, True, False)
        elif name == "ExtraMobEggDrops":
            write_loot_overrides(v_leg, JAR_1201, False, False, False, False, True)
        else:
            builder_fn(v_leg, False, "1.16")

        old_zip = dp_dir / "builds" / f"{name}-{leg_label}.zip"
        zip_dir(v_leg, old_zip)
        make_mod_jar(v_leg, ns, name, desc, f"[{leg_label.split('-')[0]},1.20.2)", mod_dir / f"{name}-Mod-{leg_label}.jar", old_zip)

    mod_label = f"{pv['mod_min_mc']}+"
    mod_fmt = pv["mod_fmt"]
    v_mod = dp_dir / "versions" / f"{name}-Modern-{mod_label}"
    overlays = [
        {"directory": "overlay_1_20_5_to_1_20_6", "formats": {"min_inclusive": 41, "max_inclusive": 47}, "min_format": 41, "max_format": 47},
        {"directory": "overlay_1_21_to_1_21_1",   "formats": {"min_inclusive": 48, "max_inclusive": 56}, "min_format": 48, "max_format": 56},
        {"directory": "overlay_1_21_2_to_1_21_4", "formats": {"min_inclusive": 57, "max_inclusive": 70}, "min_format": 57, "max_format": 70},
        {"directory": "overlay_1_21_5_to_1_21_10","formats": {"min_inclusive": 71, "max_inclusive": 93}, "min_format": 71, "max_format": 93},
        {"directory": "overlay_1_21_11_plus",     "formats": {"min_inclusive": 94, "max_inclusive": 999},"min_format": 94, "max_format": 999},
    ]
    if name == "ExtraNoLocateBar":
        overlays = [
            {"directory": "overlay_1_21_11_plus", "formats": {"min_inclusive": 94, "max_inclusive": 999}, "min_format": 94, "max_format": 999},
        ]
    elif name == "ExtraStackUnlocker":
        overlays = [
            {"directory": "overlay_1_21_to_1_21_1",   "formats": {"min_inclusive": 48, "max_inclusive": 56}, "min_format": 48, "max_format": 56},
            {"directory": "overlay_1_21_2_to_1_21_4", "formats": {"min_inclusive": 57, "max_inclusive": 70}, "min_format": 57, "max_format": 70},
            {"directory": "overlay_1_21_5_to_1_21_10","formats": {"min_inclusive": 71, "max_inclusive": 93}, "min_format": 71, "max_format": 93},
            {"directory": "overlay_1_21_11_plus",     "formats": {"min_inclusive": 94, "max_inclusive": 999},"min_format": 94, "max_format": 999},
        ]
    write_json(v_mod / "pack.mcmeta", {
        "pack": {
            "pack_format": mod_fmt,
            "supported_formats": {"min_inclusive": mod_fmt, "max_inclusive": 999},
            "min_format": mod_fmt,
            "max_format": 999,
            "description": f"{name} | Minecraft {pv['mod_min_mc']} - 26.2+",
        },
        "overlays": {"entries": overlays},
    })
    icon.save(v_mod / "pack.png", format="PNG")
    write_text(v_mod / "readme.txt", readme_txt)

    if name == "ExtraNoLocateBar":
        builder_fn(v_mod, True, "1.21.5+")
        builder_fn(v_mod / "overlay_1_21_11_plus", True, "1.21.11+")
    elif name == "ExtraStackUnlocker":
        builder_fn(v_mod, False, "1.20.5+")
        builder_fn(v_mod / "overlay_1_21_to_1_21_1", True, "1.21+")
        builder_fn(v_mod / "overlay_1_21_2_to_1_21_4", True, "1.21.2+")
        builder_fn(v_mod / "overlay_1_21_5_to_1_21_10", True, "1.21.5+")
        builder_fn(v_mod / "overlay_1_21_11_plus", True, "1.21.11+")
    elif name == "ExtraMobHeads":
        write_loot_overrides(v_mod, JAR_1201, False, False, False, True, False)
        write_loot_overrides(v_mod / "overlay_1_20_5_to_1_20_6", JAR_1201, False, False, True, True, False)
        write_loot_overrides(v_mod / "overlay_1_21_to_1_21_1", JAR_1214, True, True, True, True, False)
        write_loot_overrides(v_mod / "overlay_1_21_2_to_1_21_4", JAR_1214, True, True, True, True, False)
        write_loot_overrides(v_mod / "overlay_1_21_5_to_1_21_10", JAR_262, True, True, True, True, False)
    elif name == "ExtraMobEggDrops":
        write_loot_overrides(v_mod, JAR_1201, False, False, False, False, True)
        write_loot_overrides(v_mod / "overlay_1_21_to_1_21_1", JAR_1214, True, True, True, False, True)
        write_loot_overrides(v_mod / "overlay_1_21_2_to_1_21_4", JAR_1214, True, True, True, False, True)
        write_loot_overrides(v_mod / "overlay_1_21_5_to_1_21_10", JAR_262, True, True, True, False, True)
    else:
        builder_fn(v_mod, False, "1.20.2")
        builder_fn(v_mod / "overlay_1_20_5_to_1_20_6", False, "1.20.5+")
        builder_fn(v_mod / "overlay_1_21_to_1_21_1", True, "1.21+")
        builder_fn(v_mod / "overlay_1_21_2_to_1_21_4", True, "1.21.2+")
        builder_fn(v_mod / "overlay_1_21_5_to_1_21_10", True, "1.21.5+")
        builder_fn(v_mod / "overlay_1_21_11_plus", True, "1.21.11+")

    mod_zip = dp_dir / "builds" / f"{name}-Modern-{mod_label}.zip"
    zip_dir(v_mod, mod_zip)
    make_mod_jar(v_mod, ns, name, desc, f"[{pv['mod_min_mc']},)", mod_dir / f"{name}-Mod-{mod_label}.jar", mod_zip)
    print(f"Built {name} (datapack + mod)")


def build_allinone_pack():
    name = "ExtraHyperSurvival"
    ns = "extrahypersurvival"
    desc = "Complete HyperSurvival bundle combining all 16 Extra datapacks without loot table conflicts."
    dp_dir = ROOT / name
    mod_dir = MODS_ROOT / name
    for d in (dp_dir / "versions", dp_dir / "builds", mod_dir):
        if d.exists():
            shutil.rmtree(d)

    icon = make_pictogram("diamond", (0, 235, 255), 128)
    dp_dir.mkdir(parents=True, exist_ok=True)
    icon.save(dp_dir / "icon.png", format="PNG")
    mod_dir.mkdir(parents=True, exist_ok=True)
    icon.save(mod_dir / "icon.png", format="PNG")

    readme_txt = make_readme_txt(name, ns, desc)

    def populate(target: Path, singular: bool, ver_mode: str, jar: Path, modern_121: bool, use_components: bool):
        build_nophantoms(target, singular, ver_mode)
        build_antimobgrief(target, singular, ver_mode)
        build_oldpvp(target, singular, ver_mode)
        build_worldheight(target, singular, ver_mode)
        build_stackunlocker(target, singular, ver_mode)
        build_mobhealthbar(target, singular, ver_mode)
        build_multitool(target, singular, ver_mode)
        build_enderpocket(target, singular, ver_mode)
        build_playerheaddrop(target, singular, ver_mode)
        build_deathban(target, singular, ver_mode)
        build_mineablespawner(target, singular, ver_mode)
        build_sleepanytime(target, singular, ver_mode)
        build_nolocatebar(target, singular, ver_mode)
        build_craftrecipes(target, singular, ver_mode)
        write_loot_overrides(target, jar, singular, modern_121, use_components, include_heads=True, include_eggs=True)

        tag_fn = "tags/function" if singular else "tags/functions"
        write_json(target / "data" / "minecraft" / tag_fn / "load.json", {
            "values": [
                "extranophantoms:load", "extraantimobgrief:load", "extraoldpvp:load",
                "extraworldheight:load", "extrastackunlocker:load", "extramobhealthbar:load",
                "extramultitool:load", "extraenderpocket:load", "extradeathban:load",
                "extramineablespawner:load", "extrasleepanytime:load", "extranolocatebar:load",
                "extracraftrecipes:load", "extraletterheads:load",
            ]
        })
        write_json(target / "data" / "minecraft" / tag_fn / "tick.json", {
            "values": [
                "extranophantoms:tick", "extraantimobgrief:tick", "extraoldpvp:tick",
                "extrastackunlocker:tick", "extramobhealthbar:tick", "extramultitool:tick",
                "extraenderpocket:tick", "extradeathban:tick", "extracraftrecipes:tick",
            ]
        })

    v_old = dp_dir / "versions" / f"{name}-1.16-1.20.1"
    if name == "ExtraLetterHeads":
        # Direct-to-ZIP fast generation avoids 15,000+ slow NTFS small-file writes
        old_zip = dp_dir / "builds" / f"{name}-1.16-1.20.1.zip"
        old_zip.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(old_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("pack.mcmeta", json.dumps({"pack": {"pack_format": 15, "description": f"{name} (1.16 - 1.20.1)"}}, indent=2))
            zf.write(dp_dir / "icon.png", "pack.png")
            zf.writestr("readme.txt", readme_txt.lstrip("\n").rstrip() + "\n")
            write_letterheads_to_zip(zf, "", False, "1.16", include_load_tag=True)
        make_mod_jar(v_old, ns, name, desc, "[1.16.5,1.20.2)", mod_dir / f"{name}-Mod-1.16.5-1.20.1.jar", old_zip)

        mod_zip = dp_dir / "builds" / f"{name}-Modern-1.20.2+.zip"
        mcmeta_lh = {
            "pack": {
                "pack_format": 18,
                "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
                "min_format": 18,
                "max_format": 999,
                "description": f"{name} | Minecraft 1.20.2 - 26.2+",
            },
            "overlays": {
                "entries": [
                    {"directory": "overlay_1_20_5_to_1_20_6", "formats": {"min_inclusive": 41, "max_inclusive": 47}, "min_format": 41, "max_format": 47},
                    {"directory": "overlay_1_21_to_1_21_4",   "formats": {"min_inclusive": 48, "max_inclusive": 70}, "min_format": 48, "max_format": 70},
                    {"directory": "overlay_1_21_5_plus",      "formats": {"min_inclusive": 71, "max_inclusive": 999},"min_format": 71, "max_format": 999},
                ]
            },
        }
        with zipfile.ZipFile(mod_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("pack.mcmeta", json.dumps(mcmeta_lh, indent=2))
            zf.write(dp_dir / "icon.png", "pack.png")
            zf.writestr("readme.txt", readme_txt.lstrip("\n").rstrip() + "\n")
            write_letterheads_to_zip(zf, "", False, "1.20.2", include_load_tag=True)
            write_letterheads_to_zip(zf, "overlay_1_20_5_to_1_20_6", False, "1.20.5+", include_load_tag=True)
            write_letterheads_to_zip(zf, "overlay_1_21_to_1_21_4", True, "1.21+", include_load_tag=True)
            write_letterheads_to_zip(zf, "overlay_1_21_5_plus", True, "1.21.5+", include_load_tag=True)
        make_mod_jar(v_old, ns, name, desc, "[1.20.2,)", mod_dir / f"{name}-Mod-1.20.2+.jar", mod_zip)
        print(f"Built {name} (datapack + mod via fast ZIP)")
        return

    write_json(v_old / "pack.mcmeta", {"pack": {"pack_format": 15, "description": f"{name} (1.16 - 1.20.1)"}})
    icon.save(v_old / "pack.png", format="PNG")
    write_text(v_old / "readme.txt", readme_txt)
    populate(v_old, False, "1.16", JAR_1201, False, False)
    old_zip = dp_dir / "builds" / f"{name}-1.16-1.20.1.zip"
    zip_dir(v_old, old_zip)
    with zipfile.ZipFile(old_zip, "a", zipfile.ZIP_DEFLATED) as zf:
        write_letterheads_to_zip(zf, "", False, "1.16", include_load_tag=False)
    make_mod_jar(v_old, ns, name, desc, "[1.16.5,1.20.2)", mod_dir / f"{name}-Mod-1.16.5-1.20.1.jar", old_zip)

    v_mod = dp_dir / "versions" / f"{name}-Modern-1.20.2+"
    write_json(v_mod / "pack.mcmeta", {
        "pack": {
            "pack_format": 18,
            "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
            "min_format": 18,
            "max_format": 999,
            "description": f"{name} | Complete Bundle (1.20.2 - 26.2+)",
        },
        "overlays": {
            "entries": [
                {"directory": "overlay_1_20_5_to_1_20_6", "formats": {"min_inclusive": 41, "max_inclusive": 47}, "min_format": 41, "max_format": 47},
                {"directory": "overlay_1_21_to_1_21_1",   "formats": {"min_inclusive": 48, "max_inclusive": 56}, "min_format": 48, "max_format": 56},
                {"directory": "overlay_1_21_2_to_1_21_4", "formats": {"min_inclusive": 57, "max_inclusive": 70}, "min_format": 57, "max_format": 70},
                {"directory": "overlay_1_21_5_to_1_21_10","formats": {"min_inclusive": 71, "max_inclusive": 93}, "min_format": 71, "max_format": 93},
                {"directory": "overlay_1_21_11_plus",     "formats": {"min_inclusive": 94, "max_inclusive": 999},"min_format": 94, "max_format": 999},
            ]
        },
    })
    icon.save(v_mod / "pack.png", format="PNG")
    write_text(v_mod / "readme.txt", readme_txt)
    populate(v_mod, False, "1.20.2", JAR_1201, False, False)
    populate(v_mod / "overlay_1_20_5_to_1_20_6", False, "1.20.5+", JAR_1201, False, True)
    populate(v_mod / "overlay_1_21_to_1_21_1", True, "1.21+", JAR_1214, True, True)
    populate(v_mod / "overlay_1_21_2_to_1_21_4", True, "1.21.2+", JAR_1214, True, True)
    populate(v_mod / "overlay_1_21_5_to_1_21_10", True, "1.21.5+", JAR_262, True, True)
    populate(v_mod / "overlay_1_21_11_plus", True, "1.21.11+", JAR_262, True, True)
    mod_zip = dp_dir / "builds" / f"{name}-Modern-1.20.2+.zip"
    zip_dir(v_mod, mod_zip)
    with zipfile.ZipFile(mod_zip, "a", zipfile.ZIP_DEFLATED) as zf:
        write_letterheads_to_zip(zf, "", False, "1.20.2", include_load_tag=False)
        write_letterheads_to_zip(zf, "overlay_1_20_5_to_1_20_6", False, "1.20.5+", include_load_tag=False)
        write_letterheads_to_zip(zf, "overlay_1_21_to_1_21_1", True, "1.21+", include_load_tag=False)
        write_letterheads_to_zip(zf, "overlay_1_21_2_to_1_21_4", True, "1.21.2+", include_load_tag=False)
        write_letterheads_to_zip(zf, "overlay_1_21_5_to_1_21_10", True, "1.21.5+", include_load_tag=False)
        write_letterheads_to_zip(zf, "overlay_1_21_11_plus", True, "1.21.11+", include_load_tag=False)
    make_mod_jar(v_mod, ns, name, desc, "[1.20.2,)", mod_dir / f"{name}-Mod-1.20.2+.jar", mod_zip)
    print(f"Built {name} (datapack + mod)")


def main():
    for name, ns, plugin_name, sym, accent, desc, fn, _ in PACK_DEFS:
        build_single_pack(name, ns, plugin_name, sym, accent, desc, fn)
    build_allinone_pack()


if __name__ == "__main__":
    main()
