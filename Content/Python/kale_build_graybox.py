"""
KALE - Graybox builder for the vertical slice (step 1: village square -> castle road).

Run inside the Unreal Editor (Output Log, "Cmd" mode):
    py "C:/OyunProjeler/KALE/Content/Python/kale_build_graybox.py"

Creates (or rebuilds) /Game/Kale/Maps/L_Proto_Village.
Re-running is safe: actors in the "Graybox", "Lighting" and "Gameplay" outliner
folders are deleted and rebuilt, anything else you placed by hand is kept.

Units are centimeters (UE default). +X points from the village toward the castle.
"""

import math
import unreal

MAP_PATH = "/Game/Kale/Maps/L_Proto_Village"
MANAGED_FOLDERS = ("Graybox", "Lighting", "Gameplay")

CUBE = "/Engine/BasicShapes/Cube.Cube"            # 100 cm, centered pivot
CYLINDER = "/Engine/BasicShapes/Cylinder.Cylinder"  # 100 cm dia x 100 cm, centered pivot

MAT_GRAY = "/Game/LevelPrototyping/Materials/MI_PrototypeGrid_Gray.MI_PrototypeGrid_Gray"
MAT_GRAY2 = "/Game/LevelPrototyping/Materials/MI_PrototypeGrid_Gray_02.MI_PrototypeGrid_Gray_02"
MAT_DARK = "/Game/LevelPrototyping/Materials/MI_PrototypeGrid_TopDark.MI_PrototypeGrid_TopDark"

# --- Layout data -----------------------------------------------------------

SQUARE_SIZE = 4000.0   # 40 m x 40 m village square
GROUND_TOP = 0.0

# Village houses: (label, x, y, width, depth, height). Doors face the square center.
# Flat earth roofs (toprak dam), typical for the region.
HOUSES = [
    ("House_DedeOsman",   -1200.0, -2900.0, 1000.0, 800.0, 450.0),
    ("House_GulizarNine",  1000.0, -2900.0,  800.0, 700.0, 400.0),
    ("House_Muhtar",      -1200.0,  2900.0, 1200.0, 900.0, 550.0),
    ("Coffeehouse",        1000.0,  2900.0, 1000.0, 700.0, 400.0),
    ("School",            -2900.0,  -800.0,  900.0, 1400.0, 450.0),
    ("House_Elif",        -2900.0,  1400.0,  800.0, 700.0, 400.0),
]

# Road waypoints (x, y, z = walking surface height). First point = north edge of square.
ROAD_POINTS = [
    (2000.0,      0.0,    0.0),
    (8000.0,   1500.0,  800.0),
    (12000.0, -1500.0, 1800.0),
    (17000.0,  2000.0, 3000.0),
    (21000.0, -1000.0, 4200.0),
    (25000.0,  1000.0, 5200.0),
    (27400.0,     0.0, 6000.0),
]
ROAD_WIDTH = 400.0
LANDING_SIZE = 800.0

# Castle hill and castle.
HILL_CENTER = (30500.0, 0.0)
HILL_SIZE = 6000.0
HILL_TOP = 6000.0
COURT_SIZE = 3000.0
WALL_THICK = 200.0
WALL_HEIGHT = 800.0
GATE_WIDTH = 400.0
TOWER_DIA = 600.0
TOWER_HEIGHT = 1200.0

# --- Helpers ---------------------------------------------------------------

actor_sys = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
level_sys = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)

_cube = unreal.load_asset(CUBE)
_cyl = unreal.load_asset(CYLINDER)
_mats = {k: unreal.load_asset(p) for k, p in (("gray", MAT_GRAY), ("gray2", MAT_GRAY2), ("dark", MAT_DARK))}


def _rot(pitch=0.0, yaw=0.0, roll=0.0):
    return unreal.Rotator(roll=roll, pitch=pitch, yaw=yaw)


def spawn_mesh(mesh, label, folder, center, size, pitch=0.0, yaw=0.0, mat="gray"):
    """Spawn a static mesh actor. size is (x, y, z) in cm for a 100 cm base mesh."""
    actor = actor_sys.spawn_actor_from_object(mesh, unreal.Vector(*center), _rot(pitch, yaw))
    actor.set_actor_label(label)
    actor.set_folder_path(folder)
    actor.set_actor_scale3d(unreal.Vector(size[0] / 100.0, size[1] / 100.0, size[2] / 100.0))
    comp = actor.get_component_by_class(unreal.StaticMeshComponent)
    if comp and _mats.get(mat):
        comp.set_material(0, _mats[mat])
    return actor


def box(label, folder, center, size, pitch=0.0, yaw=0.0, mat="gray"):
    return spawn_mesh(_cube, label, folder, center, size, pitch, yaw, mat)


def box_on_ground(label, folder, x, y, size, base_z=GROUND_TOP, yaw=0.0, mat="gray"):
    """Box whose bottom sits at base_z."""
    return box(label, folder, (x, y, base_z + size[2] / 2.0), size, yaw=yaw, mat=mat)


def cylinder_on_ground(label, folder, x, y, dia, height, base_z=GROUND_TOP, mat="gray2"):
    return spawn_mesh(_cyl, label, folder, (x, y, base_z + height / 2.0), (dia, dia, height), mat=mat)


def try_set(obj, prop, value):
    try:
        obj.set_editor_property(prop, value)
    except Exception as exc:  # property names can differ between engine versions
        unreal.log_warning("KALE graybox: could not set {}: {}".format(prop, exc))


# --- Level setup -----------------------------------------------------------

def open_or_create_level():
    if unreal.EditorAssetLibrary.does_asset_exist(MAP_PATH):
        level_sys.load_level(MAP_PATH)
        for actor in actor_sys.get_all_level_actors():
            folder = str(actor.get_folder_path())
            if folder.split("/")[0] in MANAGED_FOLDERS:
                actor_sys.destroy_actor(actor)
    else:
        if not level_sys.new_level(MAP_PATH):
            raise RuntimeError("Could not create level " + MAP_PATH)


def build_lighting():
    f = "Lighting"
    sun = actor_sys.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 1000), _rot(pitch=-45.0, yaw=35.0))
    sun.set_actor_label("Sun")
    sun.set_folder_path(f)
    try_set(sun.get_component_by_class(unreal.DirectionalLightComponent), "atmosphere_sun_light", True)

    sky = actor_sys.spawn_actor_from_class(unreal.SkyAtmosphere, unreal.Vector(0, 0, 0))
    sky.set_actor_label("SkyAtmosphere")
    sky.set_folder_path(f)

    skylight = actor_sys.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 500))
    skylight.set_actor_label("SkyLight")
    skylight.set_folder_path(f)
    sl_comp = skylight.get_component_by_class(unreal.SkyLightComponent)
    try_set(sl_comp, "mobility", unreal.ComponentMobility.MOVABLE)
    try_set(sl_comp, "real_time_capture", True)

    fog = actor_sys.spawn_actor_from_class(unreal.ExponentialHeightFog, unreal.Vector(0, 0, 0))
    fog.set_actor_label("HeightFog")
    fog.set_folder_path(f)

    clouds = actor_sys.spawn_actor_from_class(unreal.VolumetricCloud, unreal.Vector(0, 0, 0))
    clouds.set_actor_label("Clouds")
    clouds.set_folder_path(f)


def build_ground():
    # Large valley floor covering village, road and castle hill.
    box("Ground", "Graybox/Terrain", (15000.0, 0.0, GROUND_TOP - 50.0), (80000.0, 40000.0, 100.0), mat="gray2")


def build_village():
    f = "Graybox/Village"
    half = SQUARE_SIZE / 2.0
    # Square paving, slightly raised so it reads against the ground.
    box("VillageSquare", f, (0.0, 0.0, GROUND_TOP + 2.5), (SQUARE_SIZE, SQUARE_SIZE, 5.0), mat="dark")

    # Fountain (cesme) in the middle.
    box_on_ground("Fountain", f, 0.0, 0.0, (300.0, 120.0, 200.0), mat="gray2")
    box_on_ground("FountainTrough", f, 0.0, 150.0, (300.0, 150.0, 60.0), mat="gray2")

    for label, x, y, w, d, h in HOUSES:
        yaw = math.degrees(math.atan2(-y, -x))  # +X of the house faces the square center
        box_on_ground(label, f + "/Houses", x, y, (d, w, h), yaw=yaw)
        # Door marker on the front face, 2.2 m tall: quick scale reference.
        dx, dy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        box_on_ground(label + "_Door", f + "/Houses", x + dx * (d / 2.0 + 5.0), y + dy * (d / 2.0 + 5.0),
                      (10.0, 120.0, 220.0), yaw=yaw, mat="dark")

    # Mosque + minaret on the south side: landmark visible from the road.
    box_on_ground("Mosque", f, -half - 2400.0, -400.0, (1200.0, 1400.0, 700.0))
    cylinder_on_ground("Minaret", f, -half - 2400.0, 600.0, 300.0, 2200.0)


def build_road():
    f = "Graybox/Road"
    for i in range(len(ROAD_POINTS) - 1):
        ax, ay, az = ROAD_POINTS[i]
        bx, by, bz = ROAD_POINTS[i + 1]
        dx, dy, dz = bx - ax, by - ay, bz - az
        horiz = math.hypot(dx, dy)
        length = math.hypot(horiz, dz)
        yaw = math.degrees(math.atan2(dy, dx))
        pitch = math.degrees(math.atan2(dz, horiz))
        # Thick slab: top face is the road, body reaches below the ground like an embankment.
        thick = max(az, bz) + 300.0
        p, yw = math.radians(pitch), math.radians(yaw)
        up = (-math.sin(p) * math.cos(yw), -math.sin(p) * math.sin(yw), math.cos(p))
        mid = ((ax + bx) / 2.0, (ay + by) / 2.0, (az + bz) / 2.0)
        center = (mid[0] - up[0] * thick / 2.0, mid[1] - up[1] * thick / 2.0, mid[2] - up[2] * thick / 2.0)
        box("Road_{:02d}".format(i + 1), f, center, (length, ROAD_WIDTH, thick), pitch=pitch, yaw=yaw, mat="dark")
        unreal.log("KALE graybox: Road_{:02d} length {:.0f} m, slope {:.1f} deg".format(i + 1, length / 100.0, pitch))

    # Flat landings at every bend (covers joints, rest spots for later stamina design).
    for i, (x, y, z) in enumerate(ROAD_POINTS[1:], start=1):
        h = z - GROUND_TOP + 300.0
        box("Landing_{:02d}".format(i), f, (x, y, z - h / 2.0), (LANDING_SIZE, LANDING_SIZE, h), mat="gray2")


def build_castle():
    f = "Graybox/Castle"
    cx, cy = HILL_CENTER
    box_on_ground("CastleHill", "Graybox/Terrain", cx, cy, (HILL_SIZE, HILL_SIZE, HILL_TOP - GROUND_TOP), mat="gray2")

    half = COURT_SIZE / 2.0
    base = HILL_TOP
    side_len = COURT_SIZE + WALL_THICK
    # East, north, south walls.
    box_on_ground("Wall_East", f, cx + half, cy, (WALL_THICK, side_len, WALL_HEIGHT), base_z=base)
    box_on_ground("Wall_North", f, cx, cy + half, (side_len, WALL_THICK, WALL_HEIGHT), base_z=base)
    box_on_ground("Wall_South", f, cx, cy - half, (side_len, WALL_THICK, WALL_HEIGHT), base_z=base)
    # West wall split by the gate (faces the road).
    seg = (side_len - GATE_WIDTH) / 2.0
    off = GATE_WIDTH / 2.0 + seg / 2.0
    box_on_ground("Wall_West_A", f, cx - half, cy - off, (WALL_THICK, seg, WALL_HEIGHT), base_z=base)
    box_on_ground("Wall_West_B", f, cx - half, cy + off, (WALL_THICK, seg, WALL_HEIGHT), base_z=base)

    for name, sx, sy in (("Tower_NW", -1, 1), ("Tower_SW", -1, -1), ("Tower_NE", 1, 1), ("Tower_SE", 1, -1)):
        cylinder_on_ground(name, f, cx + sx * half, cy + sy * half, TOWER_DIA, TOWER_HEIGHT, base_z=base)

    box_on_ground("Keep", f, cx + half / 2.0, cy, (1000.0, 1000.0, 1500.0), base_z=base)


def build_gameplay():
    start = actor_sys.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(-1500.0, 0.0, GROUND_TOP + 120.0), _rot(yaw=0.0))
    start.set_actor_label("PlayerStart_Village")
    start.set_folder_path("Gameplay")


def main():
    open_or_create_level()
    build_lighting()
    build_ground()
    build_village()
    build_road()
    build_castle()
    build_gameplay()
    level_sys.save_current_level()
    unreal.log("KALE graybox: built and saved " + MAP_PATH)


main()
