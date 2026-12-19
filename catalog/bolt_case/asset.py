"""A bolt case for a crossbow, worn at the belt: a stiff leather box a little narrower at its foot, an iron band round
its mouth, the fletched ends of a dozen bolts showing out of it, stitched seams down its edges and a belt loop on its
back (+y). About 0.42 m tall."""
import random

from propsmith import prop
from propsmith.materials import material
from propsmith.shapes import box, cylinder

# Overall: a case 11 cm wide, 8 cm deep and 34 cm tall, with the bolts' ends 8 cm over its mouth.
W, D, H = 0.11, 0.08, 0.34
FOOT_H = 0.05
BOLTS, BOLT_R, BOLT_OUT = 12, 0.0055, 0.08
LOOP_W, LOOP_H = 0.05, 0.07

LEATHER = (0.16, 0.08, 0.035)  # linear RGB
LEATHER_DARK = (0.09, 0.045, 0.02)
IRON = (0.1, 0.1, 0.105)
WOOD = (0.26, 0.17, 0.09)
FLETCH = (0.35, 0.3, 0.22)
STITCH = (0.3, 0.25, 0.17)


@prop
def bolt_case():
    rnd = random.Random(3)
    leather = material("bolt_case_leather", LEATHER, rough=0.75, vary=0.25, scale=30)
    dark = material("bolt_case_leather_dark", LEATHER_DARK, rough=0.8, vary=0.25, scale=30)
    iron = material("bolt_case_iron", IRON, rough=0.5, metal=0.8, vary=0.3, scale=40)
    wood = material("bolt_case_bolt", WOOD, vary=0.22, scale=40)
    fletch = material("bolt_case_fletching", FLETCH, rough=0.9, vary=0.3, scale=60)
    stitch = material("bolt_case_stitching", STITCH, rough=0.85, vary=0.2, scale=120)

    # The case: a darker foot, the body over it, an iron band round the mouth.
    box("foot", (W * 0.9, D * 0.9, FOOT_H), (0, 0, FOOT_H / 2), dark, bevel=0.01)
    box("body", (W, D, H - FOOT_H), (0, 0, FOOT_H + (H - FOOT_H) / 2 - 0.002), leather, bevel=0.012)
    box("band", (W + 0.006, D + 0.006, 0.022), (0, 0, H - 0.014), iron, bevel=0.004)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(f"seam_{sx}_{sy}", (0.005, 0.005, H - FOOT_H - 0.04),
                (sx * (W / 2 - 0.002), sy * (D / 2 - 0.002), FOOT_H + (H - FOOT_H) / 2), stitch, bevel=0.001)
    # The belt loop on the back.
    box("loop", (LOOP_W, 0.012, LOOP_H), (0, D / 2 + 0.005, H - 0.06 - LOOP_H / 2), dark, bevel=0.004)

    # The bolts' ends out of the mouth, each with three vanes, a little out of line.
    cols, rows = 4, 3
    for i in range(BOLTS):
        cx = (i % cols - (cols - 1) / 2) * (W * 0.8 / cols)
        cy = (i // cols - (rows - 1) / 2) * (D * 0.75 / rows)
        lean = (rnd.uniform(-4, 4), rnd.uniform(-4, 4), 0)
        z = H - 0.04 + rnd.uniform(-0.01, 0.01)
        cylinder(f"bolt_{i}", BOLT_R, BOLT_OUT + 0.04, (cx, cy, z), wood, segments=6, rot=lean, bevel=0)
        for k, a in enumerate((0, 120, 240)):
            box(f"bolt_{i}_vane_{k}", (0.0012, 0.009, 0.04), (cx, cy, z + BOLT_OUT + 0.01), fletch,
                rot=(lean[0], lean[1], a), bevel=0)
