"""A holy symbol worn as an amulet, standing on edge as it hangs: a round bronze disc with a raised rim and a sun of
eight rays round a domed boss on its face (-y), a bail on its top and a short cord loop through it. About 7 cm across."""
import math

from propsmith import prop
from propsmith.materials import material
from propsmith.shapes import box, cylinder, torus

# Overall: a disc 7 cm across, 6 mm thick, with the bail and loop 11 cm tall.
DISC_R, DISC_T = 0.035, 0.006
RAYS, RAY_L, RAY_W = 8, 0.016, 0.006
BOSS_R = 0.009
LOOP_R = 0.014

BRONZE = (0.42, 0.27, 0.09)  # linear RGB
BRONZE_DARK = (0.24, 0.15, 0.05)
CORD = (0.2, 0.14, 0.08)


@prop
def holy_symbol():
    bronze = material("holy_symbol_bronze", BRONZE, rough=0.35, metal=0.9, vary=0.15, scale=60)
    dark = material("holy_symbol_bronze_dark", BRONZE_DARK, rough=0.5, metal=0.85, vary=0.2, scale=60)
    cord = material("holy_symbol_cord", CORD, rough=0.85, vary=0.2, scale=120)

    cz = DISC_R  # the disc stands on its rim
    # The disc, its face to -y (a cylinder grows along +z; turned 90 deg about x it grows to -y).
    cylinder("disc", DISC_R, DISC_T, (0, DISC_T / 2, cz), dark, segments=24, rot=(90, 0, 0), bevel=0.0015)
    torus("rim", DISC_R - 0.002, 0.0022, (0, -DISC_T / 2, cz), bronze, rot=(90, 0, 0), major=24, minor=6)
    # The sun: a domed boss and eight rays standing out of the face.
    cylinder("boss", BOSS_R, 0.004, (0, -DISC_T / 2 + 0.0005, cz), bronze, r_top=BOSS_R * 0.55, segments=16,
             rot=(90, 0, 0), bevel=0.001)
    for i in range(RAYS):
        a = 2 * math.pi * i / RAYS
        r = BOSS_R + RAY_L / 2 + 0.002
        box(f"ray_{i}", (RAY_W, 0.003, RAY_L), (math.sin(a) * r, -DISC_T / 2 - 0.001, cz + math.cos(a) * r), bronze,
            rot=(0, math.degrees(a), 0), bevel=0.0008)
    # A bail on top and the cord loop through it.
    torus("bail", 0.005, 0.0016, (0, 0, cz + DISC_R + 0.004), bronze, rot=(0, 90, 0), major=12, minor=5)
    torus("loop", LOOP_R, 0.0022, (0, 0, cz + DISC_R + 0.008 + LOOP_R), cord, rot=(90, 0, 0), major=16, minor=5)
