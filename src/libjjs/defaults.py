from . import nodes

_NODE_BUILDERS: dict[str, str] = {
    "WAIT": "WAIT",
    "SKILL": "SKILL",
    "SPECIAL": "SPECIAL",
    "ANIMATION": "ANIMATION",
    "SFX": "SOUND",
    "VELO": "VELOCITY",
    "CONNECT": "CONNECT",
    "HITBOX": "HITBOX",
    "BRANCH": "BRANCH",
    "VISUAL": "VISUAL",
    "GRAB": "GRAB",
    "PROJECTILE": "PROJECTILE",
    "COUNTER": "COUNTER",
    "TAG": "TAG",
    "STATE": "STATE",
    "TELEPORT": "TELEPORT",
    "PARTICLE": "PARTICLE_EMITTER",
    "NPC": "NPC",
    "NPCCMD": "NPC_COMMAND",
    "ULTGIB": "ADD_AWAKENING",
    "HPGIB": "ADD_HEALTH",
    "EVGIB": "ADD_EVASION",
    "HITCNCL": "HIT_CANCEL",
    "SETCD": "SET_COOLDOWN",
    "LOOP": "LOOP",
    "LOOK": "LOOK",
    "SETMELEE": "SET_MELEE",
}

NODE_DEFAULTS = {k: getattr(nodes, v)() for k, v in _NODE_BUILDERS.items()}


PROPERTIES_DEFAULTS = {
    "DMG": 1,
    "KNOCK": 1,
    "INV": False,
    "REP": False,
    "REP2": False,
    "AWK": False,
    "KEEP": False,
    "AWK2": False,
    "USE": False,
    "USEONDEATH": False,
    "NOSTUN": False,
    "NOCANCEL": False,
    "VAR": "-",
    "PARALLEL": False,
}

CONDITIONS_DEFAULTS = {
    "AIR": {"FLIP": False},
    "JUMP": {"FLIP": False},
    "AIM": {"FLIP": False, "RANGE": 75, "REQUIRE SIGHT": False},
    "ULT": {"FLIP": False},
    "BAR": {"AMOUNT": 5, "FLIP": False},
    "DUR": {"DURABILITY": 1},
    "HP": {"AMOUNT": 10, "FLIP": False},
    "DOMAIN": {"FLIP": False},
    "HOLD": {"FLIP": False},
}
