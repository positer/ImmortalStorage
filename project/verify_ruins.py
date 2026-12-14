"""Check generated assets or pass packaged jars as arguments. Requires nbtlib."""

from pathlib import Path
from io import BytesIO
import gzip
import json
import sys
import zipfile
import nbtlib

from ruins import ROOT, SITES, GRIDS, NS


def verify(read):
    def data(name):
        return json.loads(read("data/immortalstorage/" + name + ".json"))

    languages = [
        json.loads(read("assets/immortalstorage/lang/" + lang + ".json"))
        for lang in ["zh_cn", "en_us"]
    ]
    assert data("tags/worldgen/structure/ruins")["values"] == [
        "#" + NS + "ruins_" + group for group in GRIDS
    ]
    seen = set()
    for group in GRIDS:
        grid = data("worldgen/structure_set/ruins_" + group)
        assert data("tags/worldgen/structure/ruins_" + group)["values"] == [
            entry["structure"] for entry in grid["structures"]
        ]
        place = grid["placement"]
        assert place["spacing"] > place["separation"] > 0 and place["salt"] not in seen
        seen.add(place["salt"])
        assert [(s["structure"], s["weight"]) for s in grid["structures"]] == [
            (NS + n, w) for g, n, w, _, _ in SITES if g == group
        ]
        rewards, pages, medicine, *extras = data("loot_table/chests/" + group)["pools"]
        assert rewards["rolls"] > 0 and pages["conditions"][0]["chance"] == 0.7
        chances = {e.get("name"): e["weight"] for e in medicine["entries"]}
        assert medicine["rolls"] == 1 and sum(chances.values()) == 100
        assert NS + "ascension_dan" not in chances
        assert chances.get(NS + "immortal_pill", 0) <= (2 if group == "end" else 0)
        assert chances.get(NS + "breakthrough_pill", 0) <= (
            5 if group in ("end", "court") else 0
        )
        assert len(extras) == int(group in ("watch", "sect", "end"))
        if extras:
            assert extras[0]["entries"][0]["name"] == NS + "jade_guide"
        for page in pages["entries"]:
            title, body = page["functions"]
            for part in [title["name"], *body["lore"]]:
                assert all(lang.get(part["translate"]) for lang in languages)
    for group, name, _, height, denominator in SITES:
        conf = data("worldgen/structure/" + name)
        assert (
            conf["start_pool"] == NS + name
            and conf["start_height"]["absolute"] == height
        )
        choices = data("worldgen/template_pool/" + name)["elements"]
        assert [c["weight"] for c in choices] == (
            [denominator - 1, 1] if denominator else [1]
        )
        for i, c in enumerate(choices):
            ident = c["element"]["location"]
            assert ident == NS + name + ("_sage" if i else "")
            key = "data/immortalstorage/structure/" + ident.split(":")[1] + ".nbt"
            contents = read(key)
            assert contents == (ROOT / key).read_bytes()
            t = nbtlib.File.parse(BytesIO(gzip.decompress(contents)))
            size = list(map(int, t["size"]))
            assert max(size) <= 48
            palette = [str(e["Name"]) for e in t["palette"]]
            blocks = {}
            chests = []
            for b in t["blocks"]:
                pos = tuple(map(int, b["pos"]))
                assert pos not in blocks and all(0 <= p < s for p, s in zip(pos, size))
                block = palette[int(b["state"])]
                blocks[pos] = block
                if block == "minecraft:chest":
                    assert (
                        str(b["nbt"]["LootTable"]) == NS + "chests/" + group
                        and "Items" not in b["nbt"]
                    )
                    chests.append(pos)

            def empty(pos):
                return blocks.get(pos, "minecraft:air") == "minecraft:air"

            digs = [
                b
                for b in t["blocks"]
                if blocks[tuple(map(int, b["pos"]))].startswith("minecraft:suspicious_")
            ]
            assert len(digs) == (2 if group in ("watch", "beast") else 0)
            for b in digs:
                x, y, z = map(int, b["pos"])
                assert blocks[x, y, z] == "minecraft:suspicious_" + (
                    "sand" if group == "watch" else "gravel"
                )
                assert empty((x, y + 1, z)) and not empty((x, y - 1, z))
                assert b["nbt"]["LootTable"] == NS + "archaeology/" + group
                assert data("loot_table/archaeology/" + group)["pools"][0]["rolls"] == 1
            assert len(chests) == 1
            x, y, z = chests[0]
            assert (
                empty((x, y + 1, z))
                and any(
                    empty((x + dx, y, z + dz))
                    and empty((x + dx, y + 1, z + dz))
                    and not empty((x + dx, y - 1, z + dz))
                    for dx, dz in [(1, 0), (-1, 0), (0, 1), (0, -1)]
                )
                and not empty((x, y - 1, z))
            )
            assert len(t["entities"]) == i
            if i:
                ent = t["entities"][0]
                assert ent["nbt"]["Xp"] > 0 and "Offers" not in ent["nbt"]
                assert ent["nbt"]["VillagerData"]["level"] == 1
                assert (
                    str(ent["nbt"]["VillagerData"]["profession"])
                    == NS + "immortal_sage"
                )
                x, y, z = map(int, ent["blockPos"])
                assert (
                    empty((x, y, z))
                    and empty((x, y + 1, z))
                    and not empty((x, y - 1, z))
                )
                assert blocks[x, y, z - 1] == NS + "immortal_furnace"
            print(ident, size, len(blocks), "OK")


def verify_sage_trades(read):
    expected = [
        ["spirit_iron", "crude_pill_embryo"],
        ["crude_pill", "spirit_iron"],
        ["crude_spirit_iron", "spirit_crystal"],
        ["spirit_core"],
        ["spirit_sword"],
    ]
    for level, products in enumerate(expected, 1):
        key = f"data/immortalstorage/trade_set/immortal_sage/level_{level}.json"
        group = json.loads(read(key))
        assert group["amount"] == len(group["trades"]) == len(products)
        for ident, item in zip(group["trades"], products):
            assert ident.startswith(NS)
            trade = json.loads(read("data/immortalstorage/villager_trade/" + ident[len(NS):] + ".json"))
            assert trade["gives"]["id"] == NS + item
            assert trade["max_uses"] > 0 and trade["xp"] > 0
            if level == 1:
                assert trade["wants"]["id"] == "minecraft:emerald"


if __name__ == "__main__":
    if len(sys.argv) == 1:
        verify(lambda key: (ROOT / key).read_bytes())
        target = Path("project/version-compat/neoforge/mc-26.1.2-nf-26.1.2.94/src/main/resources")
        verify_sage_trades(lambda key: (target / key).read_bytes())
    for name in sys.argv[1:]:
        with zipfile.ZipFile(name) as jar:
            assert not any(
                "RuinShots" in k
                or "codex-clipboard" in k
                or k == "data/c/tags/item/tools/wrench.json"
                for k in jar.namelist()
            )
            for icon in ("true_yuan", "immortal_yuan"):
                k = "assets/immortalstorage/textures/item/" + icon + ".png"
                assert jar.read(k) == (ROOT / k).read_bytes()
            verify(jar.read)
            adapter = json.loads(jar.read("META-INF/immortalstorage/version-adapter.json"))
            if adapter["minecraft_version"] == "26.1.2":
                verify_sage_trades(jar.read)
