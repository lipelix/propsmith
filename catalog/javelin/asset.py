"""A javelin standing on its butt, as held: a light ash shaft along +z on a small iron ferrule, a leather wrap at its
balance where the hand throws it, and a narrow iron socket under a leaf-shaped steel head with its edges to ±x and its
flats to ±y (the short class of spears, about 1.5 m)."""
from propsmith import grip, prop
from propsmith.materials import material
from propsmith.shapes import cylinder, torus

# Overall: 1.5 m from butt to point.
SHAFT_L, SHAFT_R = 1.3, 0.0135
FERRULE_L = 0.035
SOCKET_L = 0.075
HEAD_L, HEAD_W, HEAD_T = 0.17, 0.036, 0.007  # the leaf: its length, widest across the edges, thickness at the ridge
WIDEST = 0.38  # of the head's length, from its foot
WRAP_Z, WRAP_L = 0.62, 0.14  # the throwing grip at the balance point
HAND = 0.085

WOOD = (0.26, 0.17, 0.09)  # linear RGB
IRON = (0.1, 0.1, 0.105)
STEEL = (0.32, 0.32, 0.33)
LEATHER = (0.12, 0.06, 0.03)
CORD = (0.2, 0.14, 0.08)


@prop
def javelin():
    wood = material("javelin_shaft", WOOD, vary=0.22, scale=20)
    iron = material("javelin_iron", IRON, rough=0.5, metal=0.8, vary=0.3, scale=25)
    steel = material("javelin_steel", STEEL, rough=0.3, metal=0.9, vary=0.12, scale=24)
    leather = material("javelin_leather", LEATHER, rough=0.75, vary=0.25, scale=40)
    cord = material("javelin_cord", CORD, rough=0.85, vary=0.2, scale=60)

    # Shaft on its ferrule, thinning a little towards the head.
    cylinder("ferrule", SHAFT_R * 1.15, FERRULE_L, (0, 0, 0), iron, r_top=SHAFT_R * 1.03, segments=8, bevel=0.003)
    cylinder("shaft", SHAFT_R, SHAFT_L - FERRULE_L, (0, 0, FERRULE_L), wood, r_top=SHAFT_R * 0.88, segments=8,
             bevel=0.002)
    # The wrap at the balance, bound with cord at both ends.
    z0 = WRAP_Z - WRAP_L / 2
    cylinder("wrap", SHAFT_R * 1.12, WRAP_L, (0, 0, z0), leather, segments=8, bevel=0.002)
    for i, z in enumerate((z0, z0 + WRAP_L)):
        torus(f"wrap_cord_{i}", SHAFT_R * 1.14, 0.0028, (0, 0, z), cord, major=8, minor=4)

    # Socket over the shaft's end, then the leaf head: a diamond in section (four-sided cones, edges to ±x),
    # flattened across y, widening to WIDEST of its length and drawn out to the point.
    top = SHAFT_L
    cylinder("socket", SHAFT_R * 1.02, SOCKET_L, (0, 0, top - 0.035), iron, r_top=SHAFT_R * 0.72, segments=8,
             bevel=0.002)
    torus("socket_ring", SHAFT_R * 1.04, 0.0025, (0, 0, top - 0.03), iron, major=8, minor=4)
    hz = top - 0.035 + SOCKET_L - 0.008
    foot = cylinder("head_foot", SHAFT_R * 0.7, HEAD_L * WIDEST, (0, 0, hz), steel, r_top=HEAD_W / 2, segments=4,
                    bevel=0.001)
    point = cylinder("head_point", HEAD_W / 2, HEAD_L * (1 - WIDEST), (0, 0, hz + HEAD_L * WIDEST), steel,
                     r_top=0.0008, segments=4, bevel=0.001)
    for part in (foot, point):
        part.scale = (1, HEAD_T / HEAD_W, 1)

    # The hand round the wrap, along the shaft towards the head.
    grip("main", (0, 0, WRAP_Z), (0, 0, 1))
