"""Generate the IS ruins from the repo root. Python 3.11+, nbtlib 2."""

import gzip
import io
import json
import math
import random
from pathlib import Path

import nbtlib as n

ROOT = Path("project/neoforge-1.21.1-mdk/src/main/resources")
NS = "immortalstorage:"
DATA = ROOT / "data/immortalstorage"
AIR = "air"
# group, name, weight, start Y, chance denominator for an inhabited variant
SITES = [
    ("sect", "cloud_sect", 5, -3, 3),
    ("sect", "drifting_sect", 2, 156, 3),
    ("sect", "buried_sect", 3, -35, 3),
    ("watch", "broken_watch", 1, 132, 4),
    ("court", "cinder_court", 3, 30, 0),
    ("court", "buried_court", 2, 7, 0),
    ("beast", "ashen_beast", 1, 31, 0),
    ("end", "last_watch", 1, 110, 0),
]
# Size in chunks. Large and small sites have independent placement grids.
GRIDS = dict(
    sect=(54, 22), watch=(35, 14), court=(45, 19), beast=(28, 11), end=(31, 12)
)
BIOMES = dict(
    sect=[
        "plains",
        "sunflower_plains",
        "meadow",
        "forest",
        "birch_forest",
        "cherry_grove",
        "taiga",
        "savanna",
    ],
    watch="#minecraft:is_overworld",
    court="#minecraft:is_nether",
    beast="#minecraft:is_nether",
    end=["end_highlands", "end_midlands", "end_barrens", "small_end_islands"],
)


def save(path, data):
    path = DATA / (path + ".json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf8",
        newline="\n",
    )


def mc(name):
    return name if ":" in name else "minecraft:" + name


def ints(pos):
    return n.List[n.Int](pos)


class Site:
    def __init__(self, group, name):
        self.name = name
        self.group = group
        self.nether = group in ("court", "beast")
        self.sky = name in ("drifting_sect", "broken_watch", "last_watch")
        self.buried = name.startswith("buried")
        self.blocks = {}
        self.random = random.Random(name)
        self.sage = None
        (
            self.stone,
            self.chip,
            self.rock,
            self.post,
            self.trim,
            self.roof,
            self.edge,
            self.light,
        ) = {
            "court": (
                "polished_blackstone_bricks",
                "cracked_polished_blackstone_bricks",
                "basalt",
                "red_nether_bricks",
                "chiseled_polished_blackstone",
                "nether_bricks",
                "red_nether_brick_slab",
                "shroomlight",
            ),
            "end": (
                "end_stone_bricks",
                "purpur_block",
                "end_stone",
                "purpur_pillar",
                "purpur_block",
                "purpur_block",
                "purpur_slab",
                "end_stone_bricks",
            ),
        }.get(
            group,
            (
                "stone_bricks",
                "mossy_stone_bricks",
                "andesite",
                "stripped_mangrove_log",
                "oxidized_cut_copper",
                "dark_prismarine",
                "prismarine_brick_slab",
                "sea_lantern",
            ),
        )

    def put(self, x, y, z, block, **props):
        self.blocks[x, y, z] = (block, tuple(sorted(props.items())))

    def line(self, x, y, z, X, Y, Z, block, **props):
        for i in range(x, X + 1):
            for j in range(y, Y + 1):
                for k in range(z, Z + 1):
                    self.put(i, j, k, block, **props)

    def terrace(self, r):
        # A clipped square above a ragged, tapered keel. Vaults have a dry lining.
        p = self.put
        for x in range(-r, r + 1):
            for z in range(-r, r + 1):
                d = max(abs(x), abs(z), (abs(x) + abs(z)) * 0.61)
                if d > r and (r < 20 or d > r + 2):
                    continue
                depth = (
                    int(max(0, r - d) * 0.65) + self.random.randint(2, 4)
                    if self.sky
                    else 4
                )
                for y in range(-depth, 0):
                    p(x, y, z, self.rock if y < -1 else self.stone)
                tile = (
                    self.trim if abs(x) == 2 or abs(z) == 2 or d > r - 1 else self.stone
                )
                if self.random.random() < 0.19:
                    tile = self.chip
                p(x, 0, z, tile)
                if self.buried:
                    top = 26 - int(d * 0.22)
                    self.line(x, 1, z, x, top, z, AIR)
                    p(x, top + 1, z, self.rock)
                    if max(abs(x), abs(z)) == r or d > r + 1:
                        self.line(x, 1, z, x, top, z, self.rock)
                elif not self.sky:
                    self.line(x, 1, z, x, 20 if d < r - 1 else 8, z, AIR)
                if (max(abs(x), abs(z)) == r or d > r + 1) and (
                    self.sky or self.buried or abs(x) > 2
                ):
                    p(
                        x,
                        1,
                        z,
                        self.edge,
                        type="double" if (x + z) % 4 == 0 else "bottom",
                    )
                    if (x + z) % 4 == 0:
                        p(x, 2, z, self.light)
        if self.sky:
            for x, z in [(-3, 1), (2, -3), (3, 2)]:
                for y in range(-r // 2 - 6, -2):
                    if (x, y, z) not in self.blocks:
                        p(x, y, z, self.trim if y % 3 else self.light)
        if not self.sky and not self.buried:
            self.line(-2, -4, r + 1, 2, -1, r + 1, self.stone)
            self.line(
                -2,
                0,
                r + 1,
                2,
                0,
                r + 1,
                "blackstone_stairs" if self.nether else "stone_brick_stairs",
                facing="north",
            )
            self.line(-2, 1, r + 1, 2, 4, r + 1, AIR)

    def hall(self, cx, cz, w, d, h, damage):
        p = self.put
        for x in [-w, w]:
            for z in [-d, d]:
                p(cx + x, 1, cz + z, self.trim)
                self.line(cx + x, 2, cz + z, cx + x, h, cz + z, self.post, axis="y")
                p(cx + x, h - 1, cz + z, self.light)
        for z in [-d, d]:
            self.line(cx - w - 1, h, cz + z, cx + w + 1, h, cz + z, self.post)
        for x in [-w, w]:
            self.line(cx + x, h, cz - d - 1, cx + x, h, cz + d + 1, self.post)
        # Hip roof with raised corners, contrasting courses and broken rafters.
        for i in range(d + 2):
            a, b = w + 1 - i, d + 1 - i
            for x in range(-a, a + 1):
                for z in range(-b, b + 1):
                    if abs(x) < a and abs(z) < b:
                        continue
                    if damage and x + z > w + d - damage and x > 0:
                        continue
                    if (
                        damage
                        and x > 0
                        and z > 0
                        and self.random.random() < 0.07 * damage
                    ):
                        continue
                    y = h + 1 + i
                    if i == 0:
                        p(
                            cx + x,
                            y,
                            cz + z,
                            self.edge,
                            type="top" if abs(x) == a and abs(z) == b else "bottom",
                        )
                    else:
                        p(cx + x, y, cz + z, self.roof if b else self.trim)
                        p(cx + x, y - 1, cz + z, self.post if i == 1 else self.roof)
        for dx in [-1, 1]:
            p(cx + dx * (w - d), h + d + 3, cz, self.edge)
        p(cx, h, cz, self.light)

    def eclipse(self, z):
        # A broken measuring ring framing an obsidian pupil and a tilted disk.
        for x in range(-6, 7):
            for dy in range(-5, 6):
                r = math.hypot(x, dy)
                if 3.85 < r < 5.05 and not (x > 1 and dy > 2 and self.group != "end"):
                    self.put(
                        x, 6 + dy, z, self.light if (x * dy) % 7 == 0 else self.trim
                    )
                if r < 2.55:
                    self.put(
                        x,
                        6 + dy,
                        z,
                        "obsidian" if r < 2 or not self.nether else "crying_obsidian",
                    )
            self.put(
                x,
                6 + round(x * 0.32),
                z + 1,
                (
                    ("magma_block" if self.nether else "orange_stained_glass")
                    if x % 3
                    else self.light
                ),
            )

    def build(self):
        if self.group == "beast":
            self.skeleton()
            return
        large = self.group in ("sect", "court")
        r = 23 if large else 6
        self.terrace(r)
        if large:
            self.palace()
        else:
            self.hall(0, 0, 3, 3, 5, 3 if self.group == "watch" else 0)
            self.chest = (-2, 1, -1)
            self.sage = (2, 1, -1)
            self.put(
                0,
                1,
                0,
                "chiseled_stone_bricks" if self.group == "watch" else "purpur_pillar",
            )
            self.put(0, 2, 0, "obsidian" if self.group == "end" else "tinted_glass")
            if self.group == "end":
                self.put(0, 3, 0, NS + "immortal_art_remains")
                for x in [-4, 4]:
                    self.line(x, 1, -4, x, 4, -4, "purpur_pillar")
                    self.put(x, 5, -4, "end_rod")
                    self.put(x, 1, 3, "end_rod", facing="up")
        if not self.nether and self.group != "end":
            x, y, z = self.sage
            self.put(x, y, z - 1, NS + "immortal_furnace", facing="south")
        self.put(*self.chest, "chest", facing="south")

        if self.group != "end":
            self.weather(large)
        if large:
            self.patina()
        self.prune_debris()
        if self.group == "watch":
            # Sand washed into the two breaches in the outer paving.
            for x, z, dx in [(-4, 2, 1), (3, -4, -1)]:
                self.put(x, 0, z, "suspicious_sand")
                self.put(x + dx, 0, z, "sand")
                self.put(x, 0, z + 1, "sandstone")
                self.put(x + dx, 0, z + 1, "sand")

    def prune_debris(self):
        # Crumbling roof cuts must not leave unsupported islands of tile.
        solid = {pos for pos, (b, _) in self.blocks.items() if b != AIR}
        queue = [(0, 0, 0)]
        solid.remove(queue[0])
        while queue:
            x, y, z = queue.pop()
            for pos in (
                (x + 1, y, z),
                (x - 1, y, z),
                (x, y + 1, z),
                (x, y - 1, z),
                (x, y, z + 1),
                (x, y, z - 1),
            ):
                if pos in solid:
                    solid.remove(pos)
                    queue.append(pos)
        for pos in solid:
            self.put(*pos, AIR)

    def patina(self):
        # Gilding is scarce. A short line of molten gold marks the original axis.
        if self.nether:
            for x in [-2, 2]:
                for z in [-14, -11, -8, 3, 7, 11]:
                    self.put(x, 0, z, "gilded_blackstone")
            for x in [-3, 3]:
                self.put(x, 7, -6, "gilded_blackstone")
            for x in [-17, 17]:
                self.line(x - 1, 1, 0, x + 1, 1, 0, "polished_basalt")
                self.put(x, 2, 0, "magma_block")
                self.put(x, 3, 0, "soul_lantern")
        else:
            for x in [-17, 17]:
                self.put(x - 1, 1, 4, "lectern", facing="south")
                self.put(x + 1, 1, 4, "cartography_table")
        # Break through the rear eave and scatter fragments inside the nave.
        for x in range(-12, -7):
            for z in range(-20, -16):
                if (x + 10) ** 2 + (z + 19) ** 2 > 5:
                    continue
                self.line(x, 5, z, x, 16, z, AIR)
                if z > -20:
                    self.put(x, 1, z, self.random.choice([self.chip, self.edge]))
        for x in [-7, 7]:
            for z in [-16, -12, -9]:
                self.put(x, 0, z, self.chip)
        if self.buried:
            for x in range(-20, 21):
                for z in range(-20, 21):
                    if abs(x) + abs(z) > 37 or self.random.random() > 0.08:
                        continue
                    ceiling = 26 - int(
                        max(abs(x), abs(z), 0.61 * (abs(x) + abs(z))) * 0.22
                    )
                    self.line(
                        x,
                        ceiling - self.random.randrange(1, 5),
                        z,
                        x,
                        ceiling,
                        z,
                        self.rock,
                    )
            for x in [-5, 5]:
                self.line(x, 1, 9, x, 2, 9, self.rock)
                self.put(x, 3, 9, self.chip)
        if self.sky:
            for z in range(3, 15):
                for x in [-4, 4]:
                    self.put(x, 0, z, "tinted_glass")
                    self.put(x, -1, z, self.light if z % 3 == 0 else self.trim)
        # The armillary is deliberately suspended, held by its two measuring arms.
        for x in [-5, 5]:
            self.line(x, 1, 0, x, 6, 0, self.trim)
            self.put(x, 1, 0, self.light)
        self.put(0, 1, 0, self.trim)

    def palace(self):
        # Main sanctuary, two functional wings, processional gate and corner towers.
        p, line = self.put, self.line
        dark = self.nether
        wall = "polished_blackstone" if dark else "calcite"
        screen = "nether_brick_fence" if dark else "dark_oak_fence"
        floor = "crimson_planks" if dark else "spruce_planks"
        seats = "nether_brick_stairs" if dark else "dark_oak_stairs"
        altar = "chiseled_polished_blackstone" if dark else "chiseled_stone_bricks"
        lamp = "soul_lantern" if dark else "lantern"
        self.hall(0, -13, 13, 7, 9, 3)
        self.hall(0, 17, 7, 3, 7, 4)
        self.eclipse(0)
        line(-12, 0, -19, 12, 0, -7, floor)
        for x in range(-13, 14):
            for z in [-20, -6]:
                if z == -6 and abs(x) <= 2:
                    continue
                for y in range(1, 9):
                    p(
                        x,
                        y,
                        z,
                        (
                            self.post
                            if abs(x) in (3, 8, 13)
                            else (
                                screen
                                if 3 <= y <= 5 and abs(x) % 5 != 0
                                else self.trim if y in (1, 7) else wall
                            )
                        ),
                    )
        for sign in [-1, 1]:
            for z in range(-19, -6):
                if -14 <= z <= -12:
                    continue
                for y in range(1, 9):
                    p(sign * 13, y, z, screen if 3 <= y <= 5 else wall)
            for x in (3, 8):
                for z in (-17, -10):
                    line(x * sign, 1, z, x * sign, 8, z, self.post, axis="y")
                    p(x * sign, 1, z, self.trim)
                    p(x * sign, 7, z, self.trim)
                    p((x - 1) * sign, 6, z, lamp, hanging="true")
                    line((x - 1) * sign, 7, z, (x - 1) * sign, 8, z, self.post)
            # Reading alcoves and forge bays.
            x = sign * 17
            self.hall(x, 4, 4, 7, 6, 3)
            line(x - 3, 0, -2, x + 3, 0, 10, floor)
            for z in range(-3, 12):
                for u in [13, 21]:
                    if u == 13 and abs(z - 4) <= 1:
                        continue
                    for y in range(1, 6):
                        p(
                            u * sign,
                            y,
                            z,
                            (
                                self.post
                                if z % 4 == 1
                                else screen if 2 <= y <= 4 else wall
                            ),
                        )
            for z in [-3, 11]:
                line(x - 3, 1, z, x + 3, 4, z, wall)
                line(x - 2, 3, z, x + 2, 3, z, screen)
            for z in [-1, 2, 6, 9]:
                line(x + sign, 1, z, x + sign, 3, z, altar if dark else "bookshelf")
                p(x, 1, z, "crimson_slab" if dark else "spruce_slab", type="top")
                p(x - sign, 1, z, seats, facing="east" if sign == 1 else "west")
                p(x, 2, z, lamp)
            for z in range(-18, -7, 3):
                p(10 * sign, 1, z, altar if dark else "bookshelf")
                p(10 * sign, 2, z, lamp)
                p(6 * sign, 1, z, seats, facing="west" if sign == 1 else "east")
            line(sign * 11, 1, -19, sign * 11, 4, -19, altar if dark else "bookshelf")
            # Covered link to the gate and ceremonial piers.
            for z in range(2, 16):
                line(
                    min(sign * 9, sign * 12),
                    5,
                    z,
                    max(sign * 9, sign * 12),
                    5,
                    z,
                    self.roof,
                )
                if z % 4 == 2:
                    line(9 * sign, 1, z, 9 * sign, 4, z, self.post)
                    p(9 * sign, 4, z, self.light)
            for z in [-14, 16]:
                x = 17 * sign
                if dark:
                    for y in range(1, 17):
                        off = max(0, y - 9) // 2
                        line(
                            x + off * sign - 1,
                            y,
                            z - 1,
                            x + off * sign + 1,
                            y,
                            z + 1,
                            "blackstone" if y % 4 else self.trim,
                        )
                        p(x + off * sign, y, z + 2, "magma_block")
                    p(x + 3 * sign, 17, z, self.light)
                else:
                    self.hall(x, z, 2, 2, 5, 1)
                    self.hall(x, z, 1, 1, 10, 0)
        for z in range(-15, -5):
            line(-1, 0, z, 1, 0, z, "red_nether_bricks" if dark else "red_wool")
            for x in (-2, 2):
                p(x, 0, z, self.trim)
        line(-3, 1, -19, 3, 1, -16, self.trim)
        line(-2, 2, -19, 2, 2, -17, altar)
        line(-1, 3, -18, 1, 3, -18, seats, facing="north")
        line(-1, 4, -19, 1, 6, -19, self.trim)
        p(0, 5, -19, self.light)
        for x in range(-2, 3):
            p(x, 1, -15, seats, facing="north")
        for x in [-5, 5]:
            line(
                x,
                1,
                -14,
                x,
                1,
                -11,
                "crimson_slab" if dark else "spruce_slab",
                type="top",
            )
            p(x, 2, -14, lamp)
        p(4, 1, -16, "polished_blackstone" if dark else "cartography_table")
        self.chest = (-5, 1, -16)
        self.sage = (5, 1, -16)

    def weather(self, large):
        # Collapse the east gate and a watchtower. Keep the rear sanctuary accessible.
        def collapse(x, z, r, h):
            for i, j, k in list(self.blocks):
                if (
                    (x - i) ** 2 + (z - k) ** 2 <= r * r
                    and j >= h + abs(i - x) // 2
                    and j < 19
                ):
                    self.put(i, j, k, AIR)

        if large:
            collapse(6, 18, 5, 2)
            collapse(-17, 16, 5, 4 if not self.buried else 2)
            if self.buried:
                collapse(17, -14, 4, 5)
            for x, z in [(6, 18), (-17, 16), (12, 14), (-9, 5), (-12, -4), (5, 5)]:
                for _ in range(16):
                    i, k = x + self.random.randint(-2, 2), z + self.random.randint(
                        -2, 2
                    )
                    if abs(i) < 3 or abs(k) < 3 or (k < -6 and abs(i) < 8):
                        continue
                    if self.blocks.get((i, 1, k), (AIR,))[0] == AIR:
                        self.put(
                            i,
                            1,
                            k,
                            self.random.choice(
                                [self.edge, self.chip, self.roof, self.stone]
                            ),
                        )
                        self.put(
                            i, 0, k, "magma_block" if self.nether else "moss_block"
                        )
            # Paired processional braziers.
            for x in [-3, 3]:
                for z in [6, 14]:
                    self.put(x, 1, z, self.trim)
                    self.put(x, 2, z, "soul_campfire" if self.nether else "lantern")
            if self.nether:
                for x in [-9, 9]:
                    for z in range(-8, 10):
                        if abs(z) > 4:
                            self.put(x, 0, z, "magma_block")
            else:
                for x, z in [(-15, 15), (11, 17), (-8, -3), (15, -7), (-6, 12)]:
                    self.line(x, 1, z, x, 3, z, "oak_log", axis="y")
                    for i in range(-2, 3):
                        for k in range(-2, 3):
                            j = 4 - (i * i + k * k) // 4
                            if i * i + k * k > 5:
                                continue
                            if self.blocks.get((x + i, j, z + k), (AIR,))[0] == AIR:
                                self.put(
                                    x + i,
                                    j,
                                    z + k,
                                    "azalea_leaves" if self.buried else "cherry_leaves",
                                    persistent="true",
                                )
        else:
            collapse(4, 4, 3, 2)
            for x, z in [(4, 2), (3, 4), (4, 4), (-4, -2), (-3, 4)]:
                self.put(x, 0, z, "moss_block")
                self.put(x, 1, z, self.chip if x == 4 else "moss_carpet")

    def skeleton(self):
        for z in range(-10, 11):
            w = min(5, 12 - abs(z))
            for x in range(-w, w + 1):
                self.line(x, -3, z, x, -1, z, "blackstone")
                self.put(
                    x, 0, z, self.random.choice(["soul_soil", "soul_sand", "basalt"])
                )
                self.line(x, 1, z, x, 7, z, AIR)
            self.put(0, 1, z, "bone_block", axis="z")
        for z in range(-6, 6, 2):
            for s in [-1, 1]:
                for i, y in enumerate([1, 2, 3, 4, 5, 6]):
                    if z == -4 and s == 1 and i > 2:
                        break
                    x = [1, 2, 3, 3, 3, 2][i] * s
                    self.put(x, y, z, "bone_block", axis="x" if i in (0, 5) else "y")
                    if i in (1, 2, 5):
                        self.put(x, y - 1, z, "bone_block", axis="y")
        self.line(-2, 1, 6, 2, 4, 8, "bone_block")
        self.line(-1, 1, 9, 1, 2, 10, "bone_block")
        for s in [-1, 1]:
            self.put(s, 3, 8, "blackstone")
            self.put(s, 3, 9, "nether_wart_block")
            for i in range(4):
                self.line(
                    (2 + i // 2) * s,
                    4 + i,
                    7 - i,
                    (2 + i // 2) * s,
                    4 + i,
                    8 - i,
                    "basalt",
                )
        # Exposed deposits beside the ribs, supported even over lava.
        for x, z in [(-4, 3), (4, -3)]:
            self.put(x, 0, z, "suspicious_gravel")
            self.put(x, 0, z - 1, "gravel")
            self.put(x, 0, z + 1, "gravel")
            self.put(x + (1 if x < 0 else -1), 0, z, "gravel")
        self.chest = (1, 1, 3)
        self.put(*self.chest, "chest", facing="south")

    def export(self, inhabited):
        low = tuple(map(min, zip(*self.blocks)))
        high = tuple(map(max, zip(*self.blocks)))
        size = [b - a + 1 for a, b in zip(low, high)]
        assert max(size) <= 48

        def local(pos):
            return [v - a for v, a in zip(pos, low)]

        palette, blocks, entities = [], [], []
        states = {}
        for pos, state in sorted(self.blocks.items()):
            block, props = state
            if state not in states:
                states[state] = len(palette)
                entry = n.Compound(Name=n.String(mc(block)))
                if props:
                    entry["Properties"] = n.Compound({k: n.String(v) for k, v in props})
                palette.append(entry)
            b = n.Compound(pos=ints(local(pos)), state=n.Int(states[state]))
            if block in ("suspicious_sand", "suspicious_gravel"):
                b["nbt"] = n.Compound(
                    id=n.String("minecraft:brushable_block"),
                    LootTable=n.String(NS + "archaeology/" + self.group),
                )
            if block == "chest":
                b["nbt"] = n.Compound(
                    id=n.String("minecraft:chest"),
                    LootTable=n.String(NS + "chests/" + self.group),
                )
            blocks.append(b)
        if inhabited:
            x, y, z = local(self.sage)
            data = n.Compound(
                type=n.String("minecraft:plains"),
                profession=n.String(NS + "immortal_sage"),
                level=n.Int(1),
            )
            villager = n.Compound(
                id=n.String("minecraft:villager"),
                VillagerData=data,
                Xp=n.Int(1),
                PersistenceRequired=n.Byte(1),
            )
            entities.append(
                n.Compound(
                    pos=n.List[n.Double]([x + 0.5, y, z + 0.5]),
                    blockPos=ints([x, y, z]),
                    nbt=villager,
                )
            )
        out = io.BytesIO()
        n.File(
            {
                "DataVersion": n.Int(3955),
                "size": ints(size),
                "palette": n.List[n.Compound](palette),
                "blocks": n.List[n.Compound](blocks),
                "entities": n.List[n.Compound](entities),
            }
        ).write(out)
        name = self.name + ("_sage" if inhabited else "")
        (DATA / "structure" / f"{name}.nbt").write_bytes(
            gzip.compress(out.getvalue(), mtime=0)
        )
        print(name, size, len(blocks), len(entities))
        return dict(
            element_type="minecraft:single_pool_element",
            location=NS + name,
            processors="minecraft:empty",
            projection="rigid",
        )


def generate():
    for group, name, weight, y, chance in SITES:
        site = Site(group, name)
        site.build()
        pool = [dict(element=site.export(False), weight=max(1, chance - 1))]
        if chance:
            pool.append(dict(element=site.export(True), weight=1))
        save(
            "worldgen/template_pool/" + name,
            dict(fallback="minecraft:empty", elements=pool),
        )
        biomes = BIOMES[group]
        if isinstance(biomes, list):
            biomes = list(map(mc, biomes))
        conf = dict(
            type="minecraft:jigsaw",
            biomes=biomes,
            start_pool=NS + name,
            size=1,
            start_height=dict(absolute=y),
            max_distance_from_center=64,
            spawn_overrides={},
            step="underground_structures" if site.buried else "surface_structures",
            use_expansion_hack=False,
            liquid_settings="ignore_waterlogging",
        )
        if name == "cloud_sect":
            conf.update(
                project_start_to_heightmap="WORLD_SURFACE_WG",
                terrain_adaptation="beard_thin",
            )
        save("worldgen/structure/" + name, conf)
    save("tags/worldgen/structure/ruins", dict(values=["#" + NS + "ruins_" + g for g in GRIDS]))
    for i, (group, (spacing, separation)) in enumerate(GRIDS.items()):
        save(
            "tags/worldgen/structure/ruins_" + group,
            dict(values=[NS + name for g, name, *_ in SITES if g == group]),
        )
        placement = dict(
            type="minecraft:random_spread",
            salt=7814311 + i,
            spacing=spacing,
            separation=separation,
        )
        entries = [
            dict(structure=NS + s[1], weight=s[2]) for s in SITES if s[0] == group
        ]
        save(
            "worldgen/structure_set/ruins_" + group,
            dict(placement=placement, structures=entries),
        )


# Each note has an attribution and a pair of short lines to keep tooltips readable.
NOTES = {
    "sect": [
        (
            "守炉簿",
            "师父叫我守着炉火。",
            "第三百年，仍无人来换班。",
            "Kiln ledger",
            "Master asked me to tend the flame.",
            "Three centuries. Still no relief.",
        ),
        (
            "迁山令",
            "撤去护山阵，灵铁尽数回炉。",
            "今后只炼能随身带走的东西。",
            "Evacuation order",
            "Melt down the wards for spirit iron.",
            "Forge only what we can carry.",
        ),
        (
            "残缺的功课",
            "纳一室于窍，纳一山于掌。",
            "下一行被水洇开了。",
            "Torn exercise",
            "A room in an aperture. A hill in a hand.",
            "The next line has bled away.",
        ),
    ],
    "watch": [
        (
            "观星札",
            "天枢昨夜偏了三分。",
            "我校过罗盘，错的不是针。",
            "Watch log",
            "The pole star slipped three marks.",
            "I checked the needle twice.",
        ),
        (
            "仙亭留字",
            "下山时才过一夜。",
            "山下的孩子已白了头。",
            "On a pillar",
            "One night passed up here.",
            "The children below had gone grey.",
        ),
    ],
    "court": [
        (
            "铸师手记",
            "仙门送来一纸图样。",
            "炉心要仿那吞光之物。",
            "Foundry note",
            "A drawing came from the sect.",
            "The core must mimic the light eater.",
        ),
        (
            "封炉令",
            "第九炉吞了铁砧，也吞了火。",
            "迷你仙墟，姑且这样叫它。",
            "Sealed furnace",
            "The ninth ate the anvil and the fire.",
            "Call it a miniature ruin for now.",
        ),
    ],
    "beast": [
        (
            "兽医骨签",
            "骨头全断在同一侧。",
            "它死前，有什么在拉它？",
            "Bone tag",
            "Every rib broke on the same side.",
            "What pulled on it as it died?",
        ),
        (
            "猎队遗书",
            "兽群逆着熔岩逃。",
            "我们跟它们走。",
            "Last hunt",
            "The herd flees upstream through lava.",
            "We follow.",
        ),
    ],
    "end": [
        (
            "末站星图",
            "此地离仙墟最近。",
            "黑洞的边缘，连光也回不来。",
            "Final chart",
            "Here we draw closest to the Ruin.",
            "At the black hole’s horizon even light is lost.",
        ),
        (
            "渡界名册",
            "最后一舟已过界，诸仙尽去。",
            "空下的这一行，留给你。",
            "Departure list",
            "The last boat carried the immortals away.",
            "This blank line is yours.",
        ),
        (
            "测距末页",
            "昨日尚需十年，今日只余九载。",
            "世界在坠落。",
            "Final calculation",
            "Ten years away yesterday. Nine today.",
            "Our world is falling.",
        ),
    ],
}


# One medicine draw per chest, in percent. The remaining weight yields nothing.
MEDICINE = {
    "sect": (29, 11, 0, 0),
    "watch": (20, 5, 0, 0),
    "court": (14, 23, 3, 0),
    "beast": (16, 10, 0, 0),
    "end": (8, 26, 5, 2),
}
JADE = {"sect": 0.45, "watch": 0.3, "end": 0.35}


def special_pools(group):
    names = ("crude_pill", "refined_pill", "breakthrough_pill", "immortal_pill")
    rates = MEDICINE[group]
    entries = [
        dict(type="minecraft:item", name=NS + name, weight=w)
        for name, w in zip(names, rates)
        if w
    ]
    entries.append(dict(type="minecraft:empty", weight=100 - sum(rates)))
    yield dict(rolls=1, entries=entries)
    if group in JADE:
        yield dict(
            rolls=1,
            conditions=[dict(condition="minecraft:random_chance", chance=JADE[group])],
            entries=[dict(type="minecraft:item", name=NS + "jade_guide")],
        )


def loot():
    for group, items in {
        "watch": [
            (NS + "spirit_crystal", 5),
            (NS + "crude_pill", 3),
            (NS + "jade_guide", 1),
            ("minecraft:amethyst_shard", 3),
        ],
        "beast": [
            (NS + "spirit_iron_nugget", 4),
            (NS + "refined_pill", 1),
            ("minecraft:bone", 3),
            ("minecraft:quartz", 4),
        ],
    }.items():
        save(
            "loot_table/archaeology/" + group,
            dict(
                type="minecraft:archaeology",
                pools=[
                    dict(
                        rolls=1,
                        entries=[
                            dict(type="minecraft:item", name=name, weight=w)
                            for name, w in items
                        ],
                    )
                ],
            ),
        )
    langs = {"zh_cn": {}, "en_us": {}}
    extras = dict(
        sect="minecraft:amethyst_shard",
        watch="minecraft:spyglass",
        court=NS + "spirit_iron",
        beast="minecraft:bone",
        end="minecraft:ender_pearl",
    )
    for group, notes in NOTES.items():
        pages = []
        for i, note in enumerate(notes):
            keys = [f"ruins.immortalstorage.{group}.{i}.{j}" for j in range(3)]
            for lang, values in zip(langs, [note[:3], note[3:]]):
                langs[lang].update(zip(keys, values))
            pages.append(
                dict(
                    type="minecraft:item",
                    name="minecraft:paper",
                    functions=[
                        dict(
                            function="minecraft:set_name",
                            name=dict(translate=keys[0], color="gold", italic=False),
                        ),
                        dict(
                            function="minecraft:set_lore",
                            mode="replace_all",
                            lore=[
                                dict(translate=k, color="gray", italic=False)
                                for k in keys[1:]
                            ],
                        ),
                    ],
                )
            )
        reward = [
            dict(type="minecraft:item", name=item, weight=w)
            for item, w in [
                (NS + "spirit_crystal", 5),
                (NS + "spirit_iron_nugget", 5),
                (NS + "true_yuan", 3),
                (extras[group], 2),
            ]
        ]
        save(
            "loot_table/chests/" + group,
            dict(
                type="minecraft:chest",
                pools=[
                    dict(rolls=6 if group in ("sect", "court") else 3, entries=reward),
                    dict(
                        rolls=1,
                        conditions=[
                            dict(condition="minecraft:random_chance", chance=0.7)
                        ],
                        entries=pages,
                    ),
                    *special_pools(group),
                ],
            ),
        )
    for locale, lines in {
        "zh_cn": [
            "渡劫成功 · 第%1$s阶　仙窍拓至 %2$s × %2$s 格",
            "渡劫成功 · 第%1$s阶　界幕消散，仙窍全域开放",
            "渡劫成功 · 第%1$s阶　仙窍圆满",
        ],
        "en_us": [
            "Tribulation passed · Stage %1$s · Realm expanded to %2$s × %2$s blocks",
            "Stage %1$s · The boundary has dissolved. The realm is open.",
            "Stage %1$s · Realm perfected",
        ],
    }.items():
        for key, line in zip(("expanded", "open", "complete"), lines):
            langs[locale]["ruins.immortalstorage.realm." + key] = line
    for lang, strings in langs.items():
        path = ROOT / f"assets/immortalstorage/lang/{lang}.json"
        raw = path.read_text(encoding="utf8")
        # Remove only the generated entries, preserving translations added afterwards.
        head = (
            "\n".join(
                line
                for line in raw.splitlines()
                if not line.lstrip().startswith('"ruins.immortalstorage.')
            )
            .rstrip()[:-1]
            .rstrip()
            .removesuffix(",")
        )
        assert json.loads(head + "}") == {
            k: v
            for k, v in json.loads(raw).items()
            if not k.startswith("ruins.immortalstorage.")
        }
        path.write_bytes(
            (
                head
                + ","
                + json.dumps(strings, ensure_ascii=False, indent=2)[1:]
                + "\n"
            ).encode("utf8")
        )


if __name__ == "__main__":
    generate()
    loot()
