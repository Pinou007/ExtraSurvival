import base64
import hashlib
import json
import struct
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "letter_heads_data.json"

FEATURED_THEMES = [
    "oak", "birch", "spruce", "cherry_planks", "quartz", "cleanstone",
    "cobblestone", "gold", "diamond", "emerald", "netherite", "obsidian",
    "redstone_block", "sculk_sensor", "white", "black", "rainbow", "monitor",
]

LETTERS = list("abcdefghijklmnopqrstuvwxyz")
DIGITS = list("0123456789")


def _b64_and_uuid(tex_hash: str) -> tuple[str, str]:
    payload = json.dumps({"textures": {"SKIN": {"url": f"http://textures.minecraft.net/texture/{tex_hash}"}}}, separators=(",", ":"))
    b64 = base64.b64encode(payload.encode("utf-8")).decode("ascii")
    digest = hashlib.md5(tex_hash.encode("utf-8")).digest()
    ints = struct.unpack(">iiii", digest)
    return b64, f"[I;{ints[0]},{ints[1]},{ints[2]},{ints[3]}]"


def _head_item_nbt(display_name: str, theme_label: str, tex_hash: str, ver_mode: str) -> tuple[str, str]:
    """Return (item_spec_for_give, slot_item_compound_for_shulker) for the target MC version."""
    b64, uuid_arr = _b64_and_uuid(tex_hash)
    esc_name = display_name.replace('"', '\\"')
    esc_theme = theme_label.replace('"', '\\"')

    if ver_mode in ("1.16", "1.20.2"):
        nbt = (
            f'{{display:{{Name:\'{{"text":"{esc_name}","color":"gold","italic":false}}\','
            f'Lore:[\'{{"text":"Theme: {esc_theme} | ExtraLetterHeads","color":"gray","italic":false}}\']}},'
            f'SkullOwner:{{Id:{uuid_arr},Properties:{{textures:[{{Value:"{b64}"}}]}}}}}}'
        )
        return f"minecraft:player_head{nbt}", nbt

    if ver_mode in ("1.21.5+", "1.21.11+"):
        comps = (
            f'minecraft:custom_name={{text:"{esc_name}",color:"gold",italic:false}},'
            f'minecraft:lore=[{{text:"Theme: {esc_theme} | ExtraLetterHeads",color:"gray",italic:false}}],'
            f'minecraft:profile={{id:{uuid_arr},properties:[{{name:"textures",value:"{b64}"}}]}}'
        )
        return f"minecraft:player_head[{comps}]", comps

    # 1.20.5 - 1.21.4
    comps = (
        f'minecraft:custom_name=\'{{"text":"{esc_name}","color":"gold","italic":false}}\','
        f'minecraft:lore=[\'{{"text":"Theme: {esc_theme} | ExtraLetterHeads","color":"gray","italic":false}}\'],'
        f'minecraft:profile={{id:{uuid_arr},properties:[{{name:"textures",value:"{b64}"}}]}}'
    )
    return f"minecraft:player_head[{comps}]", comps


def _shulker_give_cmd(box_title: str, color: str, head_entries: list[tuple[str, str, str]], ver_mode: str) -> str:
    """Build a /give command for a Shulker Box pre-packed with up to 27 letter heads."""
    esc_title = box_title.replace('"', '\\"')
    if ver_mode in ("1.16", "1.20.2"):
        items = []
        for idx, (dname, tlabel, hsh) in enumerate(head_entries[:27]):
            _, tag_nbt = _head_item_nbt(dname, tlabel, hsh, ver_mode)
            items.append(f'{{Slot:{idx}b,id:"minecraft:player_head",Count:1b,tag:{tag_nbt}}}')
        return (
            f'give @s minecraft:{color}_shulker_box'
            f'{{display:{{Name:\'{{"text":"{esc_title}","color":"aqua","italic":false}}\'}},'
            f'BlockEntityTag:{{Items:[{",".join(items)}]}}}} 1'
        )

    slots = []
    for idx, (dname, tlabel, hsh) in enumerate(head_entries[:27]):
        _, comps = _head_item_nbt(dname, tlabel, hsh, ver_mode)
        slots.append(f'{{slot:{idx},item:{{id:"minecraft:player_head",count:1,components:{{{comps}}}}}}}')

    if ver_mode in ("1.21.5+", "1.21.11+"):
        return (
            f'give @s minecraft:{color}_shulker_box['
            f'minecraft:custom_name={{text:"{esc_title}",color:"aqua",italic:false}},'
            f'minecraft:container=[{",".join(slots)}]] 1'
        )

    return (
        f'give @s minecraft:{color}_shulker_box['
        f'minecraft:custom_name=\'{{"text":"{esc_title}","color":"aqua","italic":false}}\','
        f'minecraft:container=[{",".join(slots)}]] 1'
    )


def build_letterheads_dict(singular: bool, ver_mode: str) -> tuple[dict[str, str], dict[str, dict]]:
    ns = "extraletterheads"
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    fns = {
        "load": (
            f"scoreboard objectives add {ns}.cfg dummy\n"
            f"execute unless score #enabled {ns}.cfg matches 0..1 run scoreboard players set #enabled {ns}.cfg 1\n"
            f'tellraw @a {{"text":"[ExtraLetterHeads] 52 Alphabet Themes ready! Type /function {ns}:list or /function {ns}:give_all","color":"aqua"}}'
        ),
        "enable": f'scoreboard objectives add {ns}.cfg dummy\nscoreboard players set #enabled {ns}.cfg 1\ntellraw @a {{"text":"[ExtraLetterHeads] Enabled.","color":"green"}}',
        "disable": f'scoreboard objectives add {ns}.cfg dummy\nscoreboard players set #enabled {ns}.cfg 0\ntellraw @a {{"text":"[ExtraLetterHeads] Disabled.","color":"yellow"}}',
        "status": f'execute if score #enabled {ns}.cfg matches 1 run tellraw @s {{"text":"[ExtraLetterHeads] Status: ENABLED","color":"green"}}\nexecute if score #enabled {ns}.cfg matches 0 run tellraw @s {{"text":"[ExtraLetterHeads] Status: DISABLED","color":"yellow"}}',
    }

    all_symbols: set[str] = set()
    shulker_colors = ["yellow", "white", "light_gray", "pink", "lime", "cyan", "light_blue", "orange", "purple", "magenta", "green", "blue", "red", "brown", "gray", "black"]

    # 1. Per-theme + per-char functions + theme bundles (letters, numbers, symbols, all)
    for slug, info in data.items():
        label = info["label"]
        heads = info["heads"]
        letter_cmds, num_cmds, sym_cmds = [], [], []

        for key, hsh in heads.items():
            pretty_key = key.upper() if len(key) == 1 else key.replace("_", " ").title()
            item_spec, _ = _head_item_nbt(f"{label} — {pretty_key}", label, hsh, ver_mode)
            give_cmd = f"execute if score #enabled {ns}.cfg matches 1 run give @s {item_spec} 1"
            fns[f"{slug}/{key}"] = give_cmd

            if key in LETTERS:
                letter_cmds.append(give_cmd)
            elif key in DIGITS:
                num_cmds.append(give_cmd)
            else:
                all_symbols.add(key)
                sym_cmds.append(give_cmd)

        if letter_cmds:
            fns[f"{slug}/letters"] = "\n".join(letter_cmds)
        if num_cmds:
            fns[f"{slug}/numbers"] = "\n".join(num_cmds)
        if sym_cmds:
            fns[f"{slug}/symbols"] = "\n".join(sym_cmds)
        fns[f"{slug}/all"] = "\n".join(letter_cmds + num_cmds + sym_cmds)

        # Packed Shulker Box (A-Z) for clean theme kits
        box_entries = [(f"{label} — {c.upper()}", label, heads[c]) for c in LETTERS if c in heads]
        box_cmd = f"execute if score #enabled {ns}.cfg matches 1 run " + _shulker_give_cmd(f"Letters A-Z: {label}", "yellow", box_entries, ver_mode)
        fns[f"theme/{slug}"] = (
            f"function {ns}:{slug}/letters\n"
            f'tellraw @s [{{"text":"[ExtraLetterHeads] Gave {label} A-Z! More: ","color":"green"}},'
            f'{{"text":"[0-9]","color":"aqua","click_event":{{"action":"run_command","command":"/function {ns}:{slug}/numbers"}},"clickEvent":{{"action":"run_command","value":"/function {ns}:{slug}/numbers"}}}},'
            f'{{"text":" "}},'
            f'{{"text":"[Symbols]","color":"gold","click_event":{{"action":"run_command","command":"/function {ns}:{slug}/symbols"}},"clickEvent":{{"action":"run_command","value":"/function {ns}:{slug}/symbols"}}}},'
            f'{{"text":" "}},'
            f'{{"text":"[Shulker A-Z]","color":"light_purple","click_event":{{"action":"run_command","command":"/function {ns}:box/{slug}"}},"clickEvent":{{"action":"run_command","value":"/function {ns}:box/{slug}"}}}}]'
        ) if ver_mode in ("1.21.5+", "1.21.11+") else (
            f"function {ns}:{slug}/letters\n"
            f'tellraw @s [{{"text":"[ExtraLetterHeads] Gave {label} A-Z! More: ","color":"green"}},'
            f'{{"text":"[0-9]","color":"aqua","clickEvent":{{"action":"run_command","value":"/function {ns}:{slug}/numbers"}}}},'
            f'{{"text":" "}},'
            f'{{"text":"[Symbols]","color":"gold","clickEvent":{{"action":"run_command","value":"/function {ns}:{slug}/symbols"}}}},'
            f'{{"text":" "}},'
            f'{{"text":"[Shulker A-Z]","color":"light_purple","clickEvent":{{"action":"run_command","value":"/function {ns}:box/{slug}"}}}}]'
        )
        fns[f"box/{slug}"] = box_cmd

    # 2. By Letter across Featured & All Styles (/function extraletterheads:letter/a & letter_all/a)
    for ch in LETTERS:
        feat_cmds = [fns[f"{th}/{ch}"] for th in FEATURED_THEMES if th in data and ch in data[th]["heads"]]
        all_cmds = [fns[f"{th}/{ch}"] for th in data if ch in data[th]["heads"]]
        fns[f"letter/{ch}"] = "\n".join(feat_cmds)
        fns[f"letter_all/{ch}"] = "\n".join(all_cmds)

    # 3. By Character / Digit / Symbol across Featured & All Styles (/function extraletterheads:char/question, char/0...)
    for sym in sorted(all_symbols | set(DIGITS)):
        feat_cmds = [fns[f"{th}/{sym}"] for th in FEATURED_THEMES if th in data and sym in data[th]["heads"]]
        all_cmds = [fns[f"{th}/{sym}"] for th in data if sym in data[th]["heads"]]
        if feat_cmds:
            fns[f"char/{sym}"] = "\n".join(feat_cmds)
        if all_cmds:
            fns[f"char_all/{sym}"] = "\n".join(all_cmds)

    # 4. /function extraletterheads:give_all & give_tout (Gives Shulker Boxes for featured themes + links for all 52!)
    featured_boxes = []
    for i, slug in enumerate(FEATURED_THEMES[:16]):
        if slug in data:
            info = data[slug]
            box_entries = [(f"{info['label']} — {c.upper()}", info["label"], info["heads"][c]) for c in LETTERS if c in info["heads"]]
            col = shulker_colors[i % len(shulker_colors)]
            featured_boxes.append(f"execute if score #enabled {ns}.cfg matches 1 run " + _shulker_give_cmd(f"Alphabet: {info['label']} (A-Z)", col, box_entries, ver_mode))

    give_all_body = "\n".join(featured_boxes) + f'\ntellraw @s {{"text":"[ExtraLetterHeads] Gave 16 themed A-Z Shulker Boxes! Run /function {ns}:list for all 52 themes & characters.","color":"gold"}}'
    fns["give_all"] = give_all_body
    fns["give_tout"] = f"function {ns}:give_all"

    # Give all 52 theme boxes in 2 clean calls or directly
    all_boxes = [f"function {ns}:box/{slug}" for slug in data]
    fns["give_all_52_boxes"] = "\n".join(all_boxes)

    # 5. Interactive clickable theme directory (/function extraletterheads:list) & help
    theme_chunks = []
    for slug, info in data.items():
        if ver_mode in ("1.21.5+", "1.21.11+"):
            theme_chunks.append(f'{{"text":"[{info["label"]}] ","color":"yellow","click_event":{{"action":"run_command","command":"/function {ns}:theme/{slug}"}}}}')
        else:
            theme_chunks.append(f'{{"text":"[{info["label"]}] ","color":"yellow","clickEvent":{{"action":"run_command","value":"/function {ns}:theme/{slug}"}}}}')

    list_lines = [
        f'tellraw @s {{"text":"=== ExtraLetterHeads (52 Themes | Click to Get A-Z) ===","color":"gold","bold":true}}',
    ]
    for i in range(0, len(theme_chunks), 6):
        list_lines.append("tellraw @s " + "[" + ",".join(theme_chunks[i:i + 6]) + "]")
    list_lines.append(f'tellraw @s {{"text":"Quick cmds: /function {ns}:give_all | {ns}:give_tout | {ns}:letter/a | {ns}:char/question | {ns}:oak/a","color":"aqua"}}')
    fns["list"] = "\n".join(list_lines)

    fns["help"] = f"""tellraw @s {{"text":"=== ExtraLetterHeads Commands ===","color":"gold","bold":true}}
tellraw @s {{"text":"- /function {ns}:list — Browse all 52 clickable themes","color":"white"}}
tellraw @s {{"text":"- /function {ns}:give_all (or give_tout) — Get Shulker Boxes with A-Z","color":"green"}}
tellraw @s {{"text":"- /function {ns}:theme/<style> — Get A-Z of one theme (e.g. oak, quartz, cleanstone, rainbow)","color":"yellow"}}
tellraw @s {{"text":"- /function {ns}:<style>/<letter|char> — Give 1 head (e.g. oak/a, gold/star, quartz/7)","color":"aqua"}}
tellraw @s {{"text":"- /function {ns}:letter/<a-z> — Give a letter in 18+ styles","color":"light_purple"}}
tellraw @s {{"text":"- /function {ns}:char/<symbol> — Give 0-9 or symbol in 18+ styles","color":"light_purple"}}"""

    tag_fn = "tags/function" if singular else "tags/functions"
    tags = {f"data/minecraft/{tag_fn}/load.json": {"values": [f"{ns}:load"]}}
    return fns, tags


def write_letterheads_to_zip(zf, overlay_prefix: str, singular: bool, ver_mode: str, include_load_tag: bool = True):
    ns = "extraletterheads"
    fns, tags = build_letterheads_dict(singular, ver_mode)
    fn_dir = "function" if singular else "functions"
    pfx = f"{overlay_prefix}/" if overlay_prefix else ""
    for name, body in fns.items():
        zf.writestr(f"{pfx}data/{ns}/{fn_dir}/{name}.mcfunction", body.lstrip("\n").rstrip() + "\n")
    if include_load_tag:
        for tpath, tdata in tags.items():
            zf.writestr(f"{pfx}{tpath}", json.dumps(tdata, indent=2) + "\n")


def build_letterheads(base: Path, singular: bool, ver_mode: str, write_fns, add_load_tick_tags, add_toggle_header):
    ns = "extraletterheads"
    add_load_tick_tags(base, singular, ns, has_tick=False)
    fns, _ = build_letterheads_dict(singular, ver_mode)
    write_fns(base, singular, ns, fns)
