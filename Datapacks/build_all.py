import json
import os
import shutil
import zipfile
from pathlib import Path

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
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def zip_dir(src_dir: Path, out_file: Path):
    out_file.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zf:
        for fp in sorted(src_dir.rglob("*")):
            if fp.is_file():
                zf.write(fp, fp.relative_to(src_dir))


def make_mod_jar(datapack_dir: Path, mod_id: str, display_name: str, desc: str, mc_range_forge: str, out_jar: Path):
    """Package a datapack into a Universal Multi-Loader Mod JAR (Fabric + Forge + NeoForge)."""
    staging = datapack_dir.parent / f"_mod_staging_{out_jar.stem}"
    if staging.exists():
        shutil.rmtree(staging)
    shutil.copytree(datapack_dir, staging)

    # Fabric / Quilt metadata (loads data/ automatically when Fabric API / fabric-resource-loader is present)
    write_json(staging / "fabric.mod.json", {
        "schemaVersion": 1,
        "id": mod_id,
        "version": "1.0.0",
        "name": display_name,
        "description": desc,
        "authors": ["Pinou007"],
        "license": "MIT",
        "environment": "*",
        "depends": {
            "fabricloader": ">=0.14.0",
            "minecraft": ">=1.16.5",
        },
        "recommends": {
            "fabric-resource-loader-v0": "*",
            "fabric-api": "*",
        },
    })

    # Forge lowcodefml metadata
    write_text(staging / "META-INF" / "mods.toml", f'''
modLoader="lowcodefml"
loaderVersion="[1,)"
license="MIT"
showAsResourcePack=false

[[mods]]
modId="{mod_id}"
version="1.0.0"
displayName="{display_name}"
description="""{desc}"""

[[dependencies.{mod_id}]]
modId="minecraft"
mandatory=true
versionRange="{mc_range_forge}"
ordering="NONE"
side="BOTH"
''')

    # NeoForge lowcodefml metadata
    write_text(staging / "META-INF" / "neoforge.mods.toml", f'''
modLoader="lowcodefml"
loaderVersion="[1,)"
license="MIT"

[[mods]]
modId="{mod_id}"
version="1.0.0"
displayName="{display_name}"
description="""{desc}"""

[[dependencies.{mod_id}]]
modId="minecraft"
type="required"
versionRange="{mc_range_forge}"
ordering="NONE"
side="BOTH"
''')

    zip_dir(staging, out_jar)
    shutil.rmtree(staging)


def build_pack_and_mod(
    slug: str,
    mod_id: str,
    display_name: str,
    desc: str,
    build_legacy_fn,
    build_modern_fn,
):
    dp_dir = ROOT / slug
    mod_dir = MODS_ROOT / slug
    for d in (dp_dir / "versions", dp_dir / "builds", mod_dir):
        if d.exists():
            shutil.rmtree(d)

    # 1. Legacy-Modern (1.16 - 1.20.1)
    v_old = dp_dir / "versions" / f"{slug}-1.16-1.20.1"
    write_json(v_old / "pack.mcmeta", {
        "pack": {
            "pack_format": 15,
            "description": f"{display_name} (1.16 - 1.20.1)",
        }
    })
    build_legacy_fn(v_old)
    zip_dir(v_old, dp_dir / "builds" / f"{slug}-1.16-1.20.1.zip")
    make_mod_jar(v_old, mod_id, display_name, desc, "[1.16.5,1.20.2)", mod_dir / f"{slug}-Mod-1.16.5-1.20.1.jar")

    # 2. Modern Unified (1.20.2 - 26.2+)
    v_mod = dp_dir / "versions" / f"{slug}-Modern-1.20.2+"
    build_modern_fn(v_mod)
    zip_dir(v_mod, dp_dir / "builds" / f"{slug}-Modern-1.20.2+.zip")
    make_mod_jar(v_mod, mod_id, display_name, desc, "[1.20.2,)", mod_dir / f"{slug}-Mod-1.20.2+.jar")

    print(f"Built {slug} (datapacks + multi-loader mods)")


# ============================================================================
# 1. NO PHANTOMS (Disables natural + manual spawn eggs / /summon)
# ============================================================================

def nophantoms_files(base: Path, singular: bool, spawn_phantoms_rule: bool):
    fn_dir = "function" if singular else "functions"
    tag_fn_dir = "tags/function" if singular else "tags/functions"
    rule = "spawn_phantoms" if spawn_phantoms_rule else "doInsomnia"

    write_json(base / "data" / "minecraft" / tag_fn_dir / "load.json", {"values": ["nophantoms:load"]})
    write_json(base / "data" / "minecraft" / tag_fn_dir / "tick.json", {"values": ["nophantoms:tick"]})

    write_text(base / "data" / "nophantoms" / fn_dir / "load.mcfunction", f"""
scoreboard objectives add nophantoms.cfg dummy
execute unless score #enabled nophantoms.cfg matches 0..1 run scoreboard players set #enabled nophantoms.cfg 1
execute if score #enabled nophantoms.cfg matches 1 run gamerule {rule} false
""")

    write_text(base / "data" / "nophantoms" / fn_dir / "tick.mcfunction", """
execute if score #enabled nophantoms.cfg matches 1 as @e[type=minecraft:phantom] run tp @s 0 -1000 0
""")

    write_text(base / "data" / "nophantoms" / fn_dir / "disable.mcfunction", f"""
scoreboard objectives add nophantoms.cfg dummy
scoreboard players set #enabled nophantoms.cfg 1
gamerule {rule} false
tp @e[type=minecraft:phantom] 0 -1000 0
tellraw @a {{"text":"[NoPhantoms] Fantomes desactives (spawn naturel et manuel bloques).","color":"green"}}
""")

    write_text(base / "data" / "nophantoms" / fn_dir / "enable.mcfunction", f"""
scoreboard objectives add nophantoms.cfg dummy
scoreboard players set #enabled nophantoms.cfg 0
gamerule {rule} true
tellraw @a {{"text":"[NoPhantoms] Fantomes reactives.","color":"yellow"}}
""")

    write_text(base / "data" / "nophantoms" / fn_dir / "status.mcfunction", """
execute if score #enabled nophantoms.cfg matches 1 run tellraw @s {"text":"[NoPhantoms] Etat: DESACTIVES","color":"green"}
execute if score #enabled nophantoms.cfg matches 0 run tellraw @s {"text":"[NoPhantoms] Etat: ACTIFS","color":"yellow"}
""")


def build_nophantoms_legacy(base: Path):
    nophantoms_files(base, singular=False, spawn_phantoms_rule=False)


def build_nophantoms_modern(base: Path):
    write_json(base / "pack.mcmeta", {
        "pack": {
            "pack_format": 18,
            "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
            "min_format": 18,
            "max_format": 999,
            "description": "NoPhantoms | Disable natural & manual phantom spawns",
        },
        "overlays": {
            "entries": [
                {
                    "directory": "overlay_1_21_to_1_21_10",
                    "formats": {"min_inclusive": 48, "max_inclusive": 93},
                    "min_format": 48,
                    "max_format": 93,
                },
                {
                    "directory": "overlay_1_21_11_plus",
                    "formats": {"min_inclusive": 94, "max_inclusive": 999},
                    "min_format": 94,
                    "max_format": 999,
                },
            ]
        },
    })
    nophantoms_files(base, singular=False, spawn_phantoms_rule=False)
    nophantoms_files(base / "overlay_1_21_to_1_21_10", singular=True, spawn_phantoms_rule=False)
    nophantoms_files(base / "overlay_1_21_11_plus", singular=True, spawn_phantoms_rule=True)


# ============================================================================
# 2. ANTI ENDERMAN GRIEF
# ============================================================================

def build_antienderman_legacy(base: Path):
    write_json(base / "data" / "minecraft" / "tags" / "blocks" / "enderman_holdable.json", {
        "replace": True,
        "values": [],
    })


def build_antienderman_modern(base: Path):
    write_json(base / "pack.mcmeta", {
        "pack": {
            "pack_format": 18,
            "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
            "min_format": 18,
            "max_format": 999,
            "description": "AntiEndermanGrief | Prevent Endermen from picking up blocks",
        },
        "overlays": {
            "entries": [
                {
                    "directory": "overlay_1_21_plus",
                    "formats": {"min_inclusive": 48, "max_inclusive": 999},
                    "min_format": 48,
                    "max_format": 999,
                }
            ]
        },
    })
    write_json(base / "data" / "minecraft" / "tags" / "blocks" / "enderman_holdable.json", {"replace": True, "values": []})
    write_json(base / "overlay_1_21_plus" / "data" / "minecraft" / "tags" / "block" / "enderman_holdable.json", {"replace": True, "values": []})


# ============================================================================
# 3. ANTI CREEPER GRIEF (Creepers explode without breaking blocks!)
# ============================================================================

def anticreeper_files(base: Path, singular: bool, use_damage_cmd: bool):
    fn_dir = "function" if singular else "functions"
    tag_fn_dir = "tags/function" if singular else "tags/functions"

    write_json(base / "data" / "minecraft" / tag_fn_dir / "load.json", {"values": ["anticreeper:load"]})
    write_json(base / "data" / "minecraft" / tag_fn_dir / "tick.json", {"values": ["anticreeper:tick"]})

    write_text(base / "data" / "anticreeper" / fn_dir / "load.mcfunction", """
scoreboard objectives add acg.cfg dummy
execute unless score #enabled acg.cfg matches 0..1 run scoreboard players set #enabled acg.cfg 1
""")

    tick_cmds = [
        "execute if score #enabled acg.cfg matches 1 as @e[type=minecraft:creeper,tag=!acg.patched] run function anticreeper:patch_creeper",
    ]
    if use_damage_cmd:
        # Preserve player/entity hurt on explosion while keeping ExplosionRadius at 0 (zero block damage!)
        tick_cmds.append(
            "execute if score #enabled acg.cfg matches 1 as @e[type=minecraft:creeper,nbt={Fuse:1s},tag=!acg.hurt] at @s run function anticreeper:hurt_nearby"
        )
        write_text(base / "data" / "anticreeper" / fn_dir / "hurt_nearby.mcfunction", """
tag @s add acg.hurt
damage @e[distance=..4.5,type=!minecraft:item,type=!minecraft:experience_orb,type=!minecraft:creeper] 10 minecraft:explosion by @s
""")

    write_text(base / "data" / "anticreeper" / fn_dir / "tick.mcfunction", "\n".join(tick_cmds))
    write_text(base / "data" / "anticreeper" / fn_dir / "patch_creeper.mcfunction", """
data modify entity @s ExplosionRadius set value 0b
tag @s add acg.patched
""")


def build_anticreeper_legacy(base: Path):
    anticreeper_files(base, singular=False, use_damage_cmd=False)


def build_anticreeper_modern(base: Path):
    write_json(base / "pack.mcmeta", {
        "pack": {
            "pack_format": 18,
            "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
            "min_format": 18,
            "max_format": 999,
            "description": "AntiCreeperGrief | Creepers cannot destroy blocks",
        },
        "overlays": {
            "entries": [
                {
                    "directory": "overlay_1_21_plus",
                    "formats": {"min_inclusive": 48, "max_inclusive": 999},
                    "min_format": 48,
                    "max_format": 999,
                }
            ]
        },
    })
    anticreeper_files(base, singular=False, use_damage_cmd=True)
    anticreeper_files(base / "overlay_1_21_plus", singular=True, use_damage_cmd=True)


# ============================================================================
# 4. MOB HEADS + MOB SPAWN EGG DROPS (Standalone + Combined)
# ============================================================================

# Vanilla heads & Mojang official MHF_* heads (plus chance base & looting bonus)
MOB_HEAD_CONFIG = {
    # Vanilla head items
    "zombie":          {"item": "minecraft:zombie_head",          "chance": 0.05, "looting": 0.02},
    "skeleton":        {"item": "minecraft:skeleton_skull",       "chance": 0.05, "looting": 0.02},
    "wither_skeleton": {"item": "minecraft:wither_skeleton_skull","chance": 0.05, "looting": 0.02},
    "creeper":         {"item": "minecraft:creeper_head",         "chance": 0.05, "looting": 0.02},
    "piglin":          {"item": "minecraft:piglin_head",          "chance": 0.05, "looting": 0.02},
    "ender_dragon":    {"item": "minecraft:dragon_head",          "chance": 1.00, "looting": 0.00},
    # MHF_* Official Mojang Profiles -> player_head
    "blaze":           {"profile": "MHF_Blaze",        "name": "Blaze Head",          "chance": 0.06, "looting": 0.02},
    "cave_spider":     {"profile": "MHF_CaveSpider",   "name": "Cave Spider Head",    "chance": 0.06, "looting": 0.02},
    "chicken":         {"profile": "MHF_Chicken",      "name": "Chicken Head",        "chance": 0.05, "looting": 0.02},
    "cow":             {"profile": "MHF_Cow",          "name": "Cow Head",            "chance": 0.05, "looting": 0.02},
    "enderman":        {"profile": "MHF_Enderman",     "name": "Enderman Head",       "chance": 0.06, "looting": 0.02},
    "ghast":           {"profile": "MHF_Ghast",        "name": "Ghast Head",          "chance": 0.10, "looting": 0.03},
    "iron_golem":      {"profile": "MHF_Golem",        "name": "Iron Golem Head",     "chance": 0.10, "looting": 0.03},
    "magma_cube":      {"profile": "MHF_LavaSlime",    "name": "Magma Cube Head",     "chance": 0.06, "looting": 0.02},
    "mooshroom":       {"profile": "MHF_MushroomCow",  "name": "Mooshroom Head",      "chance": 0.08, "looting": 0.02},
    "ocelot":          {"profile": "MHF_Ocelot",       "name": "Ocelot Head",         "chance": 0.08, "looting": 0.02},
    "pig":             {"profile": "MHF_Pig",          "name": "Pig Head",            "chance": 0.05, "looting": 0.02},
    "sheep":           {"profile": "MHF_Sheep",        "name": "Sheep Head",          "chance": 0.05, "looting": 0.02},
    "slime":           {"profile": "MHF_Slime",        "name": "Slime Head",          "chance": 0.05, "looting": 0.02},
    "spider":          {"profile": "MHF_Spider",       "name": "Spider Head",         "chance": 0.05, "looting": 0.02},
    "squid":           {"profile": "MHF_Squid",        "name": "Squid Head",          "chance": 0.05, "looting": 0.02},
    "villager":        {"profile": "MHF_Villager",     "name": "Villager Head",       "chance": 0.08, "looting": 0.02},
    "zombified_piglin":{"profile": "MHF_PigZombie",    "name": "Zombified Piglin Head","chance": 0.05, "looting": 0.02},
    "guardian":        {"profile": "MHF_Guardian",     "name": "Guardian Head",       "chance": 0.08, "looting": 0.02},
    "witch":           {"profile": "MHF_Witch",        "name": "Witch Head",          "chance": 0.08, "looting": 0.02},
    "wither":          {"profile": "MHF_Wither",       "name": "Wither Head",         "chance": 1.00, "looting": 0.00},
}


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
    return {
        "condition": "minecraft:random_chance_with_looting",
        "chance": chance,
        "looting_multiplier": looting,
    }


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
        prof = cfg["profile"]
        label = cfg["name"]
        if use_components:
            entry = {
                "type": "minecraft:item",
                "name": "minecraft:player_head",
                "functions": [
                    {
                        "function": "minecraft:set_components",
                        "components": {"minecraft:profile": {"name": prof}},
                    },
                    {
                        "function": "minecraft:set_name",
                        "name": {"text": label, "italic": False},
                        "target": "item_name",
                    },
                ],
            }
        else:
            entry = {
                "type": "minecraft:item",
                "name": "minecraft:player_head",
                "functions": [
                    {
                        "function": "minecraft:set_nbt",
                        "tag": json.dumps({
                            "SkullOwner": prof,
                            "display": {"Name": json.dumps({"text": label, "italic": False})},
                        }),
                    }
                ],
            }

    return {"conditions": conds, "entries": [entry], "rolls": 1.0}


def make_egg_pool(mob: str, modern_121: bool) -> dict:
    # Very rare drop: 1.5% base, +0.5% per Looting level (max 3.0% with Looting III)
    return {
        "conditions": [
            {"condition": "minecraft:killed_by_player"},
            make_chance_condition(0.015, 0.005, modern_121),
        ],
        "entries": [{"type": "minecraft:item", "name": f"minecraft:{mob}_spawn_egg"}],
        "rolls": 1.0,
    }


def get_jar_entities_and_eggs(jar_path: Path, singular: bool) -> tuple[dict[str, dict], set[str]]:
    lt_prefix = "data/minecraft/loot_table/entities/" if singular else "data/minecraft/loot_tables/entities/"
    entities = {}
    eggs = set()
    with zipfile.ZipFile(jar_path, "r") as z:
        for n in z.namelist():
            if n.startswith(lt_prefix) and n.endswith(".json") and "/" not in n[len(lt_prefix):]:
                mob = n[len(lt_prefix):-5]
                entities[mob] = json.loads(z.read(n).decode("utf-8"))
            elif (n.startswith("assets/minecraft/models/item/") or n.startswith("assets/minecraft/items/")) and n.endswith("_spawn_egg.json"):
                mob = n.split("/")[-1][:-len("_spawn_egg.json")]
                eggs.add(mob)
    return entities, eggs


def write_loot_overrides(
    out_dir: Path,
    jar_path: Path,
    singular: bool,
    modern_121: bool,
    use_components: bool,
    include_heads: bool,
    include_eggs: bool,
):
    lt_folder = "loot_table" if singular else "loot_tables"
    entities, eggs = get_jar_entities_and_eggs(jar_path, singular=singular)
    written = 0
    for mob, orig_lt in entities.items():
        extra_pools = []
        if include_heads:
            hp = make_head_pool(mob, modern_121, use_components)
            if hp:
                extra_pools.append(hp)
        if include_eggs and mob in eggs:
            extra_pools.append(make_egg_pool(mob, modern_121))

        if not extra_pools:
            continue

        new_lt = json.loads(json.dumps(orig_lt))
        new_lt.setdefault("pools", []).extend(extra_pools)
        write_json(out_dir / "data" / "minecraft" / lt_folder / "entities" / f"{mob}.json", new_lt)
        written += 1
    return written


def build_mobheads_legacy(base: Path):
    write_loot_overrides(base, JAR_1201, singular=False, modern_121=False, use_components=False, include_heads=True, include_eggs=False)


def build_mobheads_modern(base: Path):
    write_json(base / "pack.mcmeta", {
        "pack": {
            "pack_format": 18,
            "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
            "min_format": 18,
            "max_format": 999,
            "description": "MobHeads | Rare mob head drops boosted by Looting",
        },
        "overlays": {
            "entries": [
                {"directory": "overlay_1_20_5_to_1_20_6", "formats": {"min_inclusive": 41, "max_inclusive": 47}, "min_format": 41, "max_format": 47},
                {"directory": "overlay_1_21_to_1_21_4",   "formats": {"min_inclusive": 48, "max_inclusive": 70}, "min_format": 48, "max_format": 70},
                {"directory": "overlay_1_21_5_plus",      "formats": {"min_inclusive": 71, "max_inclusive": 999}, "min_format": 71, "max_format": 999},
            ]
        },
    })
    write_loot_overrides(base, JAR_1201, singular=False, modern_121=False, use_components=False, include_heads=True, include_eggs=False)
    write_loot_overrides(base / "overlay_1_20_5_to_1_20_6", JAR_1201, singular=False, modern_121=False, use_components=True, include_heads=True, include_eggs=False)
    write_loot_overrides(base / "overlay_1_21_to_1_21_4", JAR_1214, singular=True, modern_121=True, use_components=True, include_heads=True, include_eggs=False)
    write_loot_overrides(base / "overlay_1_21_5_plus", JAR_262, singular=True, modern_121=True, use_components=True, include_heads=True, include_eggs=False)


def build_mobeggs_legacy(base: Path):
    write_loot_overrides(base, JAR_1201, singular=False, modern_121=False, use_components=False, include_heads=False, include_eggs=True)


def build_mobeggs_modern(base: Path):
    write_json(base / "pack.mcmeta", {
        "pack": {
            "pack_format": 18,
            "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
            "min_format": 18,
            "max_format": 999,
            "description": "MobEggDrops | Very rare spawn egg drops from mobs",
        },
        "overlays": {
            "entries": [
                {"directory": "overlay_1_21_to_1_21_4", "formats": {"min_inclusive": 48, "max_inclusive": 70}, "min_format": 48, "max_format": 70},
                {"directory": "overlay_1_21_5_plus",    "formats": {"min_inclusive": 71, "max_inclusive": 999}, "min_format": 71, "max_format": 999},
            ]
        },
    })
    write_loot_overrides(base, JAR_1201, singular=False, modern_121=False, use_components=False, include_heads=False, include_eggs=True)
    write_loot_overrides(base / "overlay_1_21_to_1_21_4", JAR_1214, singular=True, modern_121=True, use_components=True, include_heads=False, include_eggs=True)
    write_loot_overrides(base / "overlay_1_21_5_plus", JAR_262, singular=True, modern_121=True, use_components=True, include_heads=False, include_eggs=True)


# ============================================================================
# 5. ALL-IN-ONE COMBINED SURVIVAL PACK (Zero Loot Table Conflict!)
# ============================================================================

def build_allinone_legacy(base: Path):
    build_nophantoms_legacy(base)
    build_antienderman_legacy(base)
    # Merge load/tick tags cleanly for NoPhantoms + AntiCreeperGrief
    anticreeper_files(base, singular=False, use_damage_cmd=False)
    write_json(base / "data" / "minecraft" / "tags" / "functions" / "load.json", {"values": ["nophantoms:load", "anticreeper:load"]})
    write_json(base / "data" / "minecraft" / "tags" / "functions" / "tick.json", {"values": ["nophantoms:tick", "anticreeper:tick"]})
    write_loot_overrides(base, JAR_1201, singular=False, modern_121=False, use_components=False, include_heads=True, include_eggs=True)


def build_allinone_modern(base: Path):
    write_json(base / "pack.mcmeta", {
        "pack": {
            "pack_format": 18,
            "supported_formats": {"min_inclusive": 18, "max_inclusive": 999},
            "min_format": 18,
            "max_format": 999,
            "description": "HyperSurvivalAllInOne | NoPhantoms + AntiGrief + MobHeads + MobEggDrops",
        },
        "overlays": {
            "entries": [
                {"directory": "overlay_1_20_5_to_1_20_6", "formats": {"min_inclusive": 41, "max_inclusive": 47}, "min_format": 41, "max_format": 47},
                {"directory": "overlay_1_21_to_1_21_4",   "formats": {"min_inclusive": 48, "max_inclusive": 70}, "min_format": 48, "max_format": 70},
                {"directory": "overlay_1_21_5_to_1_21_10", "formats": {"min_inclusive": 71, "max_inclusive": 93}, "min_format": 71, "max_format": 93},
                {"directory": "overlay_1_21_11_plus",      "formats": {"min_inclusive": 94, "max_inclusive": 999}, "min_format": 94, "max_format": 999},
            ]
        },
    })

    # Base (1.20.2 - 1.20.4)
    nophantoms_files(base, singular=False, spawn_phantoms_rule=False)
    anticreeper_files(base, singular=False, use_damage_cmd=True)
    write_json(base / "data" / "minecraft" / "tags" / "functions" / "load.json", {"values": ["nophantoms:load", "anticreeper:load"]})
    write_json(base / "data" / "minecraft" / "tags" / "functions" / "tick.json", {"values": ["nophantoms:tick", "anticreeper:tick"]})
    write_json(base / "data" / "minecraft" / "tags" / "blocks" / "enderman_holdable.json", {"replace": True, "values": []})
    write_loot_overrides(base, JAR_1201, singular=False, modern_121=False, use_components=False, include_heads=True, include_eggs=True)

    # 1.20.5 - 1.20.6
    ov_1205 = base / "overlay_1_20_5_to_1_20_6"
    write_loot_overrides(ov_1205, JAR_1201, singular=False, modern_121=False, use_components=True, include_heads=True, include_eggs=True)

    # 1.21 - 1.21.4
    ov_121 = base / "overlay_1_21_to_1_21_4"
    nophantoms_files(ov_121, singular=True, spawn_phantoms_rule=False)
    anticreeper_files(ov_121, singular=True, use_damage_cmd=True)
    write_json(ov_121 / "data" / "minecraft" / "tags" / "function" / "load.json", {"values": ["nophantoms:load", "anticreeper:load"]})
    write_json(ov_121 / "data" / "minecraft" / "tags" / "function" / "tick.json", {"values": ["nophantoms:tick", "anticreeper:tick"]})
    write_json(ov_121 / "data" / "minecraft" / "tags" / "block" / "enderman_holdable.json", {"replace": True, "values": []})
    write_loot_overrides(ov_121, JAR_1214, singular=True, modern_121=True, use_components=True, include_heads=True, include_eggs=True)

    # 1.21.5 - 1.21.10 (updated entity loot tables e.g. 1.21.5+ pigs/cows/sheep variants)
    ov_1215 = base / "overlay_1_21_5_to_1_21_10"
    write_loot_overrides(ov_1215, JAR_262, singular=True, modern_121=True, use_components=True, include_heads=True, include_eggs=True)

    # 1.21.11+ (spawn_phantoms gamerule)
    ov_12111 = base / "overlay_1_21_11_plus"
    nophantoms_files(ov_12111, singular=True, spawn_phantoms_rule=True)


def main():
    build_pack_and_mod(
        "NoPhantoms", "nophantoms", "NoPhantoms",
        "Disables natural phantom spawning and blocks manual phantom spawning.",
        build_nophantoms_legacy, build_nophantoms_modern,
    )
    build_pack_and_mod(
        "AntiEndermanGrief", "antiendermangrief", "AntiEndermanGrief",
        "Prevents Endermen from picking up or moving any blocks.",
        build_antienderman_legacy, build_antienderman_modern,
    )
    build_pack_and_mod(
        "AntiCreeperGrief", "anticreepergrief", "AntiCreeperGrief",
        "Prevents Creeper explosions from breaking blocks while preserving combat.",
        build_anticreeper_legacy, build_anticreeper_modern,
    )
    build_pack_and_mod(
        "MobHeads", "mobheads", "MobHeads",
        "Adds a rare chance for killed mobs to drop their head, boosted by Looting.",
        build_mobheads_legacy, build_mobheads_modern,
    )
    build_pack_and_mod(
        "MobEggDrops", "mobeggdrops", "MobEggDrops",
        "Adds a very rare chance for mobs to drop their official spawn egg when killed.",
        build_mobeggs_legacy, build_mobeggs_modern,
    )
    build_pack_and_mod(
        "HyperSurvivalAllInOne", "hypersurvival", "HyperSurvival All-in-One",
        "Combines NoPhantoms, AntiEndermanGrief, AntiCreeperGrief, MobHeads, and MobEggDrops without conflicts.",
        build_allinone_legacy, build_allinone_modern,
    )


if __name__ == "__main__":
    main()
