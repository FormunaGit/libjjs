import json
import typing
import unittest

import libjjs
from libjjs import conditions, nodes, types
from libjjs.defaults import _NODE_BUILDERS, CONDITIONS_DEFAULTS, NODE_DEFAULTS

# exported in-game from a character block with every setting below changed from its default
EXPORTED_LINE = [
    {
        "RELATIVE FROM BRANCH": True,
        "TIME": 2,
        "K_NAME": "LOOK",
        "LAST HIT": 3,
        "SMOOTHNESS": 5,
        "PROJECTILE TAG": "prob",
        "HORIZONTAL ONLY": True,
    },
    {"LAST HIT": 6, "COMBO": 2, "OFFSET": 4, "K_NAME": "SETMELEE"},
    {
        "NPC ID": "npc1",
        "K_NAME": "NPCCMD",
        "KEY": 8,
        "LAST HIT": 7,
        "NPC ACTION": "Attack Target",
    },
    {"AI": "Aggressive", "NPC ID": "npc1", "K_NAME": "NPC"},
    {
        "PART SIZE": "1, 2, 3",
        "EMIT COUNT": 4,
        "TEXTURE": 12,
        "RATE": 6,
        "DURATION": 2,
        "PROJECTILE TAG": "fx",
        "BRIGHTNESS": 3,
        "LAST HIT": 9,
        "K_NAME": "PARTICLE",
    },
]

NEW_NODES = ["LOOK", "SETMELEE", "NPCCMD", "NPC", "PARTICLE"]


def build_line() -> list[dict]:
    return [
        nodes.LOOK(2, 5, True, 3, True, "prob"),
        nodes.SET_MELEE(2, 4, 6),
        nodes.NPC_COMMAND("npc1", "Attack Target", 8, 7),
        nodes.NPC("Aggressive", "npc1"),
        nodes.PARTICLE_EMITTER(
            projectile_tag="fx",
            last_hit=9,
            part_size=[1, 2, 3],
            texture=12,
            emit_count=4,
            rate=6,
            duration=2,
            brightness=3,
        ),
    ]


def export(line: list[dict], **kwargs) -> dict:
    character = libjjs.Character()
    character.create.skill("Probe", line, **kwargs)
    return json.loads(json.loads(character.export_raw())[0]["DATA"])


class NewNodesTest(unittest.TestCase):
    def test_matches_ingame_export(self):
        self.assertEqual(export(build_line())["Line"], EXPORTED_LINE)

    def test_matches_ingame_export_in_branch(self):
        data = export([], branches={"b": libjjs.Branch(build_line())})
        self.assertEqual(data["Branch"]["b"]["Line"], EXPORTED_LINE)

    def test_defaults_export_only_k_name(self):
        line = [getattr(nodes, _NODE_BUILDERS[k])() for k in _NODE_BUILDERS]
        self.assertEqual(
            export(line)["Line"], [{"K_NAME": k} for k in _NODE_BUILDERS]
        )

    def test_known_defaults(self):
        self.assertEqual(
            nodes.LOOK(),
            {
                "K_NAME": "LOOK",
                "TIME": 1,
                "SMOOTHNESS": 40,
                "HORIZONTAL ONLY": False,
                "LAST HIT": -1,
                "RELATIVE FROM BRANCH": False,
                "PROJECTILE TAG": "nil",
                "CAMERA DIRECTION": False,
                "GROUNDED": False,
            },
        )
        self.assertEqual(
            nodes.SET_MELEE(),
            {"K_NAME": "SETMELEE", "COMBO": 0, "OFFSET": 0, "LAST HIT": -1},
        )
        particle = nodes.PARTICLE_EMITTER()
        self.assertEqual(particle["K_NAME"], "PARTICLE")
        self.assertEqual(particle["EMIT COUNT"], 10)
        self.assertEqual(particle["COLOR"], "255,255,255 0,0,0")
        self.assertEqual(particle["SIZE"], "1, 0")
        self.assertEqual(particle["BRIGHTNESS"], 1)
        self.assertEqual(particle["TRANSPARENCY"], "0, 1")
        self.assertEqual(particle["LIFETIME"], "0.5, 1")
        self.assertEqual(particle["SPEED"], "5, 5")
        self.assertEqual(particle["LIGHT INFLUENCE"], 1)
        self.assertEqual(particle["FLIPBOOK FRAMERATE"], "10, 10")
        self.assertEqual(particle["ORIENTATION TYPE"], "FacingCamera")
        self.assertEqual(particle["EMISSION DIRECTION"], "Top")
        self.assertEqual(particle["SHAPE"], "Box")
        self.assertEqual(particle["SHAPE INOUT"], "Outward")

    def test_look_flags(self):
        for argument, key in (
            ("horizontal_only", "HORIZONTAL ONLY"),
            ("relative_from_branch", "RELATIVE FROM BRANCH"),
            ("camera_direction", "CAMERA DIRECTION"),
            ("grounded", "GROUNDED"),
        ):
            with self.subTest(argument):
                self.assertEqual(
                    export([nodes.LOOK(**{argument: True})])["Line"],
                    [{"K_NAME": "LOOK", key: True}],
                )

    def test_unknown_defaults_are_never_stripped(self):
        line = [
            nodes.NPC_COMMAND("nil", "Follow Target", 0, -1),
            nodes.NPC("None", "nil"),
        ]
        self.assertEqual(export(line)["Line"], line)
        self.assertEqual([len(node) for node in line], [5, 3])

    def test_extra_settings_are_exported(self):
        self.assertEqual(
            export([{**nodes.LOOK(), "SETTING NAME": True}])["Line"],
            [{"K_NAME": "LOOK", "SETTING NAME": True}],
        )


# (builder, argument, value, exported key, exported value)
NEW_SETTINGS = [
    ("LOOK", "camera_direction", True, "CAMERA DIRECTION", True),
    ("LOOK", "grounded", True, "GROUNDED", True),
    ("SOUND", "volume", 1, "VOLUME", 1),
    ("SOUND", "last_hit", 2, "LAST HIT", 2),
    ("SOUND", "client_sided", True, "CLIENT SIDED", True),
    ("HITBOX", "ignore_wakeup", False, "IGNORE WAKEUP", False),
    ("HITBOX", "link_user", 2, "LINK USER", 2),
    ("VISUAL", "size_2", [1, 2, 3], "SIZE 2", "1, 2, 3"),
    ("VISUAL", "alt_size_2", [4, 5, 6], "ALT SIZE 2", "4, 5, 6"),
    ("VISUAL", "client_sided", True, "CLIENT SIDED", True),
    ("PROJECTILE", "cancel_projectile", True, "CANCEL PROJECTILE", True),
    ("PROJECTILE", "id_check", False, "ID CHECK", False),
    ("PROJECTILE", "spawn_at_projectile_tag", "a", "SPAWN AT PROJECTILE TAG", "a"),
    ("COUNTER", "reflect", True, "REFLECT", True),
    ("COUNTER", "continue_", True, "CONTINUE", True),
    ("STATE", "state_tag", "a", "STATE TAG", "a"),
    ("STATE", "value", "Vessel", "VALUE", "Vessel"),
    ("TELEPORT", "ignore_walls", False, "IGNORE WALLS", False),
    ("ADD_HEALTH", "can_kill", True, "CAN KILL", True),
    ("PARTICLE_EMITTER", "emit_count", 0, "EMIT COUNT", 0),
    ("PARTICLE_EMITTER", "color", "1,2,3 4,5,6", "COLOR", "1,2,3 4,5,6"),
    ("PARTICLE_EMITTER", "size", [1, 0.5, 0], "SIZE", "1, 0.5, 0"),
    ("PARTICLE_EMITTER", "brightness", 2, "BRIGHTNESS", 2),
    ("PARTICLE_EMITTER", "transparency", [0, 0.5, 1], "TRANSPARENCY", "0, 0.5, 1"),
    ("PARTICLE_EMITTER", "squash", [0, 1], "SQUASH", "0, 1"),
    ("PARTICLE_EMITTER", "lifetime", [1, 2], "LIFETIME", "1, 2"),
    ("PARTICLE_EMITTER", "speed", [1, 2], "SPEED", "1, 2"),
    ("PARTICLE_EMITTER", "rotation", [1, 2], "ROTATION", "1, 2"),
    ("PARTICLE_EMITTER", "rot_speed", [1, 2], "ROT SPEED", "1, 2"),
    ("PARTICLE_EMITTER", "acceleration", [1, 2, 3], "ACCELERATION", "1, 2, 3"),
    ("PARTICLE_EMITTER", "drag", 1, "DRAG", 1),
    ("PARTICLE_EMITTER", "light_emission", 1, "LIGHT EMISSION", 1),
    ("PARTICLE_EMITTER", "light_influence", 0, "LIGHT INFLUENCE", 0),
    ("PARTICLE_EMITTER", "zoffset", 1, "ZOFFSET", 1),
    ("PARTICLE_EMITTER", "spread_angle", [1, 2, 3], "SPREAD ANGLE", "1, 2, 3"),
    ("PARTICLE_EMITTER", "position", [1, 2, 3], "POSITION", "1, 2, 3"),
    ("PARTICLE_EMITTER", "lock_to_part", True, "LOCK TO PART", True),
    ("PARTICLE_EMITTER", "limb", "Head", "BODY PART", "Head"),
    (
        "PARTICLE_EMITTER",
        "orientation_type",
        "VelocityParallel",
        "ORIENTATION TYPE",
        "VelocityParallel",
    ),
    ("PARTICLE_EMITTER", "emission_direction", "Left", "EMISSION DIRECTION", "Left"),
    ("PARTICLE_EMITTER", "flipbook_size", [4, 4], "FLIPBOOK SIZE", "4, 4"),
    ("PARTICLE_EMITTER", "flipbook_mode", "Random", "FLIPBOOK MODE", "Random"),
    ("PARTICLE_EMITTER", "flipbook_framerate", [1, 2], "FLIPBOOK FRAMERATE", "1, 2"),
    ("PARTICLE_EMITTER", "shape", "Disc", "SHAPE", "Disc"),
    ("PARTICLE_EMITTER", "shape_inout", "Inward", "SHAPE INOUT", "Inward"),
    ("PARTICLE_EMITTER", "shape_partial", 1, "SHAPE PARTIAL", 1),
    ("PARTICLE_EMITTER", "run_on_server", True, "RUN ON SERVER", True),
    ("PARTICLE_EMITTER", "client_sided", True, "CLIENT SIDED", True),
    ("PARTICLE_EMITTER", "cancel_tag", "a", "CANCEL TAG", "a"),
    ("PARTICLE_EMITTER", "cancel", True, "CANCEL", True),
    ("PARTICLE_EMITTER", "cancel_on_interrupt", True, "CANCEL ON INTERRUPT", True),
]


class NewSettingsTest(unittest.TestCase):
    def test_exports_only_the_setting(self):
        for builder, argument, value, key, exported in NEW_SETTINGS:
            with self.subTest(f"{builder}.{argument}"):
                node = getattr(nodes, builder)(**{argument: value})
                self.assertEqual(
                    export([node])["Line"],
                    [{"K_NAME": node["K_NAME"], key: exported}],
                )

    def test_defaults_are_stripped_on_export(self):
        for builder, _, _, key, _ in NEW_SETTINGS:
            with self.subTest(f"{builder}.{key}"):
                exported = export([getattr(nodes, builder)()])["Line"][0]
                self.assertNotIn(key, exported)

    def test_animation_emote_string_and_defaults(self):
        self.assertEqual(
            nodes.ANIMATION(),
            {
                "K_NAME": "ANIM",
                "ANIM_USE": [1, 1],
                "PREVIEW": [0, 15],
                "SPEED": 1,
                "FADE IN": 0.1,
                "FADE OUT": 0,
                "LAST HIT": -1,
                "LOOPED": False,
            },
        )
        self.assertEqual(
            export([nodes.ANIMATION("Legend")])["Line"],
            [{"K_NAME": "ANIM", "ANIM_USE": "Legend"}],
        )
        self.assertEqual(
            export([nodes.ANIMATION(end=5)])["Line"],
            [{"K_NAME": "ANIM", "PREVIEW": [0, 5]}],
        )

    def test_vector_accepts_tuples(self):
        self.assertEqual(
            export([nodes.PARTICLE_EMITTER(part_size=(1, 2, 3))])["Line"],
            [{"K_NAME": "PARTICLE", "PART SIZE": "1, 2, 3"}],
        )

    def test_condition_defaults(self):
        self.assertEqual(
            export([], conditions=[conditions.HAS_HEALTH(), conditions.HAS_AWK_BAR()])[
                "Req"
            ],
            [{"K_NAME": "HP"}, {"K_NAME": "BAR"}],
        )
        self.assertEqual(
            export(
                [], conditions=[conditions.HAS_HEALTH(1), conditions.HAS_AWK_BAR(2)]
            )["Req"],
            [{"K_NAME": "HP", "AMOUNT": 1}, {"K_NAME": "BAR", "AMOUNT": 2}],
        )

    def test_tooltip_and_awakening_color(self):
        character = libjjs.Character()
        character.create.skill("a", [], tooltip="Hold")
        character.create.skill("b", [], kind="AWAKENING", color="70,0,0 125,0,0")
        character.create.skill("c", [])
        skill, awakening, plain = character.raw
        self.assertEqual(skill["TOOL TIP"], "Hold")
        self.assertEqual(awakening["COLOR"], "70,0,0 125,0,0")
        self.assertNotIn("TOOL TIP", plain)


class DefaultsTest(unittest.TestCase):
    def test_all_builders_map_to_matching_k_name(self):
        for k_name in _NODE_BUILDERS:
            with self.subTest(k_name):
                self.assertEqual(NODE_DEFAULTS[k_name]["K_NAME"], k_name)

    def test_condition_defaults_match_builders(self):
        self.assertEqual(
            {k: v for k, v in conditions.HAS_HEALTH().items() if k != "K_NAME"},
            CONDITIONS_DEFAULTS["HP"],
        )
        self.assertEqual(
            {k: v for k, v in conditions.HAS_AWK_BAR().items() if k != "K_NAME"},
            CONDITIONS_DEFAULTS["BAR"],
        )
        self.assertEqual(CONDITIONS_DEFAULTS["HP"]["AMOUNT"], 10)
        self.assertEqual(CONDITIONS_DEFAULTS["BAR"]["AMOUNT"], 5)


class TypesTest(unittest.TestCase):
    def test_no_duplicate_names(self):
        for name in (
            "Effects",
            "States",
            "Skills",
            "Specials",
            "NPCPlaystyles",
            "NPCActions",
        ):
            with self.subTest(name):
                values = typing.get_args(getattr(types, name))
                self.assertEqual(len(values), len(set(values)))

    def test_animation_indices_are_unique_per_character(self):
        for name in dir(types.Animations):
            if name.startswith("_"):
                continue
            cls = getattr(types.Animations, name)
            indices = [
                tuple(getattr(cls, attr))
                for attr in dir(cls)
                if not attr.startswith("_") and isinstance(getattr(cls, attr), list)
            ]
            with self.subTest(name):
                self.assertEqual(len(indices), len(set(indices)))


if __name__ == "__main__":
    unittest.main()
