from typing import Literal, TypedDict

Number = float | Literal["inf"]
NodeKName = Literal['WAIT', 'SKILL', 'SPECIAL', 'ANIM', 'SFX', 'VELO', 'CONNECT', 'HITBOX', 'BRANCH', 'VISUAL', 'GRAB', 'PROJECTILE', 'COUNTER', 'TAG', 'STATE', 'TELEPORT', 'PARTICLE', 'NPC', 'NPCCMD', 'ULTGIB', 'HPGIB', 'EVGIB', 'HITCNCL', 'SETCD', 'LOOP', 'LOOK', 'SETMELEE']
ConditionKName = Literal["AIR", "AIM", "ULT", "BAR", "HP", "DUR", "DOMAIN", "JUMP", "HOLD"]

class Properties(TypedDict):
    DMG: Number | None
    KNOCK: Number | None
    INV: bool | None
    REP: bool | None
    REP2: bool | None
    AWK: bool | None
    KEEP: bool | None
    AWK2: bool | None
    USE: bool | None
    USEONDEATH: bool | None
    NOSTUN: bool | None
    NOCANCEL: bool | None
    VAR: str | None
    PARALLEL: bool | None

class Node(TypedDict):
    K_NAME: NodeKName

class Condition(TypedDict):
    K_NAME: ConditionKName

class Branch(TypedDict, total=False):
    Line: list[Node]
    Prop: Properties
    Req: list[Condition]

class BaseSkill(TypedDict):  # every skilltype has these fields
    NAME: str
    DATA: str


# ------------------------- #
class SkillType(BaseSkill):  # normal abilities
    K_NAME: Literal["SKILL"]
    COOLDOWN: int
    KEY: int
    ADD: bool


class MeleeType(BaseSkill):  # melee abilities
    K_NAME: Literal["MELEE"]


class ChaseType(BaseSkill):  # dash
    K_NAME: Literal["CHASE"]
    COOLDOWN: int


class AwakeningType(BaseSkill):  # g-move ability
    K_NAME: Literal["AWAKENING"]
    DURATION: int
    DELAY: int


class SpecialType(BaseSkill):  # r-move ability
    K_NAME: Literal["SPECIAL"]
    COOLDOWN: int


GenericSkill = (
    BaseSkill | SkillType | MeleeType | ChaseType | AwakeningType | SpecialType
)

#################################
Specials = Literal[
    # honored one
    "Limitless",
    # vessel
    "Combat Instincts",
    "Cleave",
    # restless gambler
    "Rhythm",
    "Door Guard",
    # ten shadows
    "Lurking Shadow",
    "Adaptation Wheel",  # mahoraga
    # perfection
    "Self Transfiguration",
    # blood manipulator
    "Convergence",
    # switcher
    "Boogie Woogie",
    # locust guy
    "Fluttering Pounce",
    # defense attorney
    "Domain Amplification",
    "No Escape",
    # star rage
    "Mass Buildup",
    # heian
    "Incantation",
    # cursed partners
    "Rika",
    # aspiring mangaka
    "Clairvoyance",
    # puppet master
    "Energy Output",
    "Offload",
    # head of the hei
    "Acceleration",
    "Projection Sorcery",
    # salaryman
    "Ratio Point",
    # monkey kid
    "Instant Transmission",
    # lucky coward
    "Helping Hand",
    # crow charmer
    "Flock",
    # disaster plants
    "Flower Field",
    # true cannon
    "Restyle",
    # black death
    "Earthen Insect Trance",
    # register
    "Discard",
    # sky bender
    "Sky Veil",
]

Effects = Literal[
    "360 Wind",
    "Afterimage",
    "Afterimage2",
    "Beam",
    "Beams",
    "Billboard",
    "Black Flash",
    "Block",
    "Blood",
    "Burst",
    "Camera",
    "Cancel",
    "Circle Glow",
    "Clash",
    "Cleave",
    "Copycat",
    "Cursed Energy",
    "Cylinder",
    "Dismantle",
    "Distortion",
    "Energy Sparks",
    "Field of View",
    "Flames",
    "Glow",
    "Ground Break",
    "HighlightCore",
    "HighlightFocus",
    "HighlightOutline",
    "Light",
    "Mass Hit",
    "Melee Trail",
    "Mesh",
    "Overlay",
    "Ring",
    "Rough Energy",
    "Screen Color",
    "Shake Heavy",
    "Shake Light",
    "Shake Medium",
    "Shine",
    "Slash",
    "Sparks",
    "Sphere",
    "Star",
    "Star Outline",
    "Strong Lightning",
    "Visibility",
    "Weak Lightning",
    "Wedge",
    "Whirl Slash",
    "Wind Expand",
    "Wind Ring",
    "Wind Streak",
]

AttackType = Literal[
    "Melee",
    "Bullet",
    "Explosion",
    "Swarm",
    "Domain",
]

States = Literal[
    "Cancel",
    "Stun",
    "IFrame",
    "NoM1",
    "NoSprint",
    "NoJump",
    "NoDash",
    "NoBlock",
    "NoParkour",
    "NoMass",
    "NoDeath",
    "DisableChase",
    "Block",
    "DirectionLock",
    "SpeedMultiplier",
    "JumpMultiplier",
    "DamageMultiplier",
    "HealthMultiplier",
    "KnockbackMultiplier",
    "Scale",
    "InSkill",
    "CameraMaxZoomDistance",
    "WakeUp",
    "Ragdoll",
    "Character",
    "Projection",
    "Bleed",
    "LastHit",
    ""
]

EasingStyles = Literal[
    "Linear",
    "Sine",
    "Quad",
    "Cubic",
    "Exponential",
    "Back",
]

EasingDirections = Literal[
    "In",
    "Out",
    "InOut",
]

ParticleShapes = Literal[
    "Box",
    "Cylinder",
    "Disc",
    "Sphere",
]

ParticleFlipbookModes = Literal[
    "Loop",
    "OneShot",
    "PingPong",
    "Random",
]

ParticleOrientations = Literal[
    "FacingCamera",
    "FacingCameraWorldUp",
    "VelocityParallel",
    "VelocityPerpendicular",
]

AIBehavior = Literal[
    "None",
    "Aggressive",
    "Passive",
    "Masher",
    "Bandit",
    "Receptionist",
]

NPCAction = Literal[
    "Follow Target",
    "Attack Target",
    "Follow Me",
    "Attack Me",
    "Stop",
    "Use Branch",
    "Use Skill",
    "Use Melee",
    "Use Chase",
    "Last Hit User",
    "Despawn",
]

BaseCharacter = Literal[
    "HONORED ONE",
    "VESSEL",
    "RESTLESS GAMBLER",
    "TEN SHADOWS",
    "MAHORAGA",
    "PERFECTION",
    "BLOOD MANIPULATOR",
    "SWITCHER",
    "LOCUST",
    "DEFENSE ATTORNEY",
    "STAR RAGE",
    "HEIAN",
    "CURSED PARTNERS",
    "ASPIRING MANGAKA",
    "PUPPET MASTER",
    "HEAD OF THE HEI",
    "SALARYMAN",
    "MONKEY KID",
    "LUCKY COWARD",
    "CROW CHARMER",
    "DISASTER PLANTS",
    "TRUE CANNON",
    "BLACK DEATH",
    "REGISTER",
    "SKY BENDER",
    "HIRED HUNTER",
]

EmissionDirection = Literal[
    "Top",
    "Bottom",
    "Front",
    "Back",
    "Right",
    "Left",
]

BodyParts = Literal[
    "HumanoidRootPart",
    "Head",
    "Torso",
    "Right Arm",
    "Left Arm",
    "Right Leg",
    "Left Leg",
]

Skills = Literal[
    "Cancel",
    # Honored One
    "Lapse Blue",
    "Reversal Red",
    "Rapid Punches",
    "Twofold Kick",
    "Lapse Blue MAX",
    "Reversal Red MAX",
    "Hollow Purple",
    "Infinite Void",
    # Vessel
    "Cursed Strikes",
    "Crushing Blow",
    "Divergent Fist",
    "Manji Kick",
    "Dismantle",
    "Open",
    "Rush",
    "Malevolent Shrine",
    # Restless Gambler
    "Reserve Balls",
    "Shutter Doors",
    "Rough Energy",
    "Fever Breaker",
    "Lucky Volley",
    "Lucky Rushdown",
    "Overwhelming Luck",
    "Energy Surge",
    # Ten Shadows
    "Rabbit Escape",
    "Nue",
    "Toad",
    "Divine Dog: Totality",
    "Max Elephant",
    "Great Serpent",
    "Shadow Swarm",
    "Mahoraga",
    # Mahoraga
    "Divine Pummel",
    "Ground Pitch",
    "Earthquake",
    "Takedown",
    "Adaptation",
    "World Slash",
    # Perfection
    "Stockpile",
    "Soul Fire",
    "Focus Strike",
    "Body Repel",
    "Idle Transfiguration",
    "Body Disfigure",
    "Spike Wrath",
    "Embodiment of Self Perfection",
    "Widespread Strikes",
    "Face Blitz",
    "Crushing Rushdown",
    "Head Splitter",
    # Blood Manipulator
    "Piercing Blood",
    "Flowing Red Scale",
    "Supernova",
    "Blood Edge",
    "Slicing Exorcism",
    "Wing King",
    "Blood Rain",
    "Plasma Wave",
    # Switcher
    "Swift Kick",
    "Brute Force",
    "Pebble Throw",
    "Elbow Drop",
    "Idol's Debut",
    "Climax Jumping",
    "Dreams",
    "Brothers",
    # Locust Guy
    "Crushing Jaws",
    "Clever",
    "Wing Throw",
    "Black Mucus",
    # Defense Attorney
    "Extended Swings",
    "Justice Served",
    "Judgement's Reach",
    "Pressing Charges",
    "Execution",
    "Final Judgement",
    "Verdict",
    "Triple Sentence",
    "Grapple",
    # Star Rage
    "Garuda Rebound",
    "Rising Rage",
    "Mass Breaker",
    "Garuda Stab",
    # Heian
    "Strong Dismantle",
    "Open FURNACE",
    "Cleave Rush",
    "Kamutoke",
    # Cursed Partners
    "Severing Path",
    "Resolute Slash",
    "Veilstep",
    "Second Wind",
    "Outburst",
    "Revolve",
    "Rika Downslam",
    "Rika Launch",
    "Rika Slam",
    "Rika Haymaker",
    "Rika Grab",
    "Rika Throw",
    "Rika Smash",
    "True Love Beam",
    "Authentic Mutual Love",
    "Elbow Rush",
    "Copy",
    "Energy Ripple",
    # Aspiring Mangaka
    "Despair",
    "Shut Up!",
    "Eye Catching",
    "Sacrilege",
    # Puppet Master
    "Ultra Spin",
    "Boost On",
    "Ultra Cannon",
    "Heat Emission",
    "Miracle Cannon",
    "Pigeon Viola",
    "Absolute Destruction",
    "Technique Charge",
    "Boost On OLD",
    "Ultra Cannon OLD",
    # Head of the Hei
    "Projection Breaker",
    "Bleedout",
    "Decisive Strike",
    "Cursory Impact",
    "Top Speed",
    "Flash Freezing",
    "Tendril Grab",
    "Time Cell Moon Palace",
    "Decisive Strike OLD",
    # Salaryman
    "Cleaving Whirlwind",
    "Severance Kick",
    "Blunt Cut",
    "Stabilize",
    "Ratio Breaker",
    "Sharpen",
    "Interrogate",
    "Collapse",
    # Monkey Kid
    "Kamehameha",
    "Ki Spam",
    "Staff Extend",
    "Staff Uppercut",
    # Lucky Coward
    "Ambush",
    "Backstab",
    "Trip",
    "Cheap Shot",
    "Ankle Cutter",
    "High Time",
    "Dirty Play",
    # Crow Charmer
    "Impetus Updraft",
    "Circling",
    "Gliding Flight",
    "Bird Control",
    # Disaster Plants
    "Root Swarm",
    "Surging Thorns",
    "Bud Shot",
    "Defense Response",
    "Cursed Buds",
    "Shining Sea of Growing Branches",
    "Flower Field",
    "Root Rampage",
    # True Cannon
    "Granite Blast",
    "Unsatisfied",
    "Second Helping",
    "Appetizer",
    '"What are you after?"',
    '"I had no idea..."',
    '"This is what dessertis like!"',
    '"You weren\'t invited."',
    # Black Death
    "Festering Strikes",
    "Detach",
    "Chokehold",
    "Roach Swarm",
    # Register
    "Gushing Wound",
    "Homerun",
    "Littering",
    "Coupon",
    "Piano Drop",
    "Garage Sale",
    "Blunt Trauma",
    "Fleche",
    "Drone Strike",
    "Pole Vault",
    "Speed Crash",
    "Mayhem",
    "Big Moves",
    "Road Rage",
    "132-Square-Foot Two-Story House",
    "Orbital Strike",
    # Sky Bender
    "Blind Rage",
    "Sky Distortion",
    "Thin Ice Breaker",
    "Turbulence",
    # Hired Hunter
    "Flourish",
    "Debilitate",
    "Transcend",
    "Rupture",
    "Lasso",
    "Whiplash",
    "Crosscut",
    "Blindside",
    "Arrogance",
]


class Animations:
    class HonoredOne:
        HollowPurple = (1, 1)
        InfiniteVoid = (1, 2)
        LapseBlue = (1, 3)
        LapseBlueMaximum = (1, 4)
        RapidPunches = (1, 5)
        ReversalRed = (1, 6)
        ReversalRedMaximum = (1, 7)
        Teleport = (1, 8)
        TwofoldHit = (1, 9)
        TwofoldKick = (1, 10)
        Ultimate = (1, 11)
        ShortVoid = (1, 12)

        class Melee:
            Melee1 = (1, 13)
            Melee2 = (1, 14)
            Melee3 = (1, 15)
            Melee4 = (1, 16)
            Up = (1, 17)
            Down = (1, 18)
            Chase = (1, 19)

    class Vessel:
        CursedStrike = (2, 1)
        CursedStrikeHit = (2, 2)
        CrushingBlow = (2, 3)

        class Variants:
            DivergentFist1 = (2, 4)
            DivergentFist2 = (2, 5)
            DivergentFist3 = (2, 6)
            DivergentFist4 = (2, 7)

        ManjiKick = (2, 8)
        ManjiKickHit = (2, 9)
        Cleave = (2, 10)
        Dismantle = (2, 11)
        FlameArrow = (2, 12)
        Rush = (2, 13)
        RushHit = (2, 14)
        MalevolentShrine = (2, 15)
        SlaughterDemon = (2, 16)
        Ultimate = (2, 17)
        UltimateEnchain = (2, 18)
        Instincts = (2, 19)

        class Melee:
            Melee1 = (2, 20)
            Melee2 = (2, 21)
            Melee3 = (2, 22)
            Melee4 = (2, 23)

        class MeleeUlt:
            Melee1 = (2, 24)
            Melee2 = (2, 25)
            Melee3 = (2, 26)
            Melee4 = (2, 27)

        class Awake2:
            Cleave2 = (2, 28)
            Dismantle2 = (2, 29)

        Transfer = (2, 30)
        TransferHit = (2, 31)

    class RestlessGambler:
        Counter = (3, 1)
        EnergySurge = (3, 2)
        FeverBuilder = (3, 3)
        IdleDeath = (3, 4)
        LuckyRushdown = (3, 5)
        LuckyVolley = (3, 6)
        OverLuck = (3, 7)
        ReserveBalls = (3, 8)
        Rhythm = (3, 9)
        RoughEnergy = (3, 10)
        ShutterDoors = (3, 11)

        class Melee:
            Melee1 = (3, 12)
            Melee2 = (3, 13)
            Melee3 = (3, 14)
            Melee4 = (3, 15)
            Up = (3, 16)
            Chase = (3, 17)

        RevengeLanding = (3, 18)

    class TenShadows:
        DivineDog = (4, 1)
        GreatSerpent = (4, 2)
        MahoragaSummon = (4, 3)
        MahoragaUse = (4, 4)
        MaxElephant = (4, 5)
        Nue = (4, 6)
        RabbitEscape = (4, 7)
        Shadow = (4, 8)
        ShadowSwarm = (4, 9)
        ShadowSwarm1 = (4, 10)
        ShadowSwarm2 = (4, 11)
        ShadowSwarmHit = (4, 12)
        ShadowSwarmRun = (4, 13)
        Ultimate = (4, 14)

        class Melee:
            Melee1 = (4, 15)
            Melee2 = (4, 16)
            Melee3 = (4, 17)
            Melee4 = (4, 18)

        Toad = (4, 19)

    class Mahoraga:
        Adaptation = (5, 1)
        DivinePummel = (5, 2)
        Earthquake = (5, 3)
        GroundPitch = (5, 4)
        Parry = (5, 5)
        Takedown = (5, 6)
        WorldSlash = (5, 7)

        class Melee:
            Melee1 = (5, 8)
            Melee2 = (5, 9)
            Melee3 = (5, 10)
            Melee4 = (5, 11)
            Up = (5, 12)
            Down = (5, 13)

    class Perfection:
        BodyRepel = (6, 1)
        CrushingRushdown = (6, 2)
        CrushingRushdownHit = (6, 3)
        DrillSplit = (6, 4)
        FaceBlitz = (6, 5)
        FocusStrike = (6, 6)
        ForceGrab = (6, 7)
        HeadSplitter = (6, 8)
        HeadSplitterHit = (6, 9)
        HeartPiercer = (6, 10)
        IdleTransfig = (6, 11)
        SelfPerfection = (6, 12)
        Soulfire = (6, 13)
        SpikeWrath = (6, 14)
        Stockpile = (6, 15)
        Ultimate = (6, 16)
        Ultimate2 = (6, 17)
        WideStrike = (6, 18)
        WideStrikeHit = (6, 19)

        class Variants:
            ChaseClub = (6, 20)
            ChaseSword = (6, 21)
            ChaseArmor = (6, 22)

        class Melee:
            Melee1 = (6, 23)
            Melee2 = (6, 24)
            Melee3 = (6, 25)
            Melee4 = (6, 26)
            Up = (6, 27)

        class MeleeClub:
            Melee1 = (6, 28)
            Melee2 = (6, 29)
            Melee3 = (6, 30)
            Melee4 = (6, 31)
            Down = (6, 32)

        class MeleeSword:
            Melee1 = (6, 33)
            Melee2 = (6, 34)
            Melee3 = (6, 35)
            Melee4 = (6, 36)

        class Armor:
            Down = (6, 37)
            Up = (6, 38)
            Melee1 = (6, 39)
            Melee2 = (6, 40)
            Melee3 = (6, 41)
            Melee4 = (6, 42)

        FaceBlitzTarget = (6, 43)

    class BloodManipulation:
        BloodEdge = (7, 1)
        BloodEdgeVictim = (7, 2)
        BloodRain = (7, 3)
        Convergence = (7, 4)
        PiercingBlood = (7, 5)
        PlasmaWave = (7, 6)
        RedScale = (7, 7)
        RedScaleAir = (7, 8)
        RedScaleVictim = (7, 9)
        SlicingExorcism = (7, 10)
        Supernova = (7, 11)
        SupernovaCounter = (7, 12)
        Ultimate = (7, 13)
        WingKing = (7, 14)
        WingKingVictim = (7, 15)

        class Melee:
            Melee1 = (7, 16)
            Melee2 = (7, 17)
            Melee3 = (7, 18)
            Melee4 = (7, 19)

        Exorcise = (7, 20)
        Hairpin = (7, 21)
        QuickDraw = (7, 22)

    class Switcher:
        Brothers = (8, 1)
        BruteForce = (8, 2)
        ClimaxJump = (8, 3)
        ClimaxJumpHit = (8, 4)
        Dreams = (8, 5)
        ElbowDrop = (8, 6)
        IdolDebut = (8, 7)
        PebbleThrow = (8, 8)
        PebbleThrowHit = (8, 9)
        SwiftKick = (8, 10)
        SwiftKickHit = (8, 11)
        Ultimate = (8, 12)
        UltimateSummon = (8, 13)

        class TakadaJoint:
            JumpStart = (8, 14)
            JumpEnd = (8, 15)
            TakadaIdle = (8, 16)
            Emote = (8, 17)

        class Clap:
            Clap1 = (8, 18)
            Clap2 = (8, 19)
            Clap3 = (8, 20)

        class Melee:
            Melee1 = (8, 21)
            Melee2 = (8, 22)
            Melee3 = (8, 23)
            Melee4 = (8, 24)

        SlideKickHit = (8, 25)
        BruteForceTarget = (8, 26)
        SlidePose = (8, 27)
        Summon = (8, 28)

    class Locust:
        BlackMucus = (9, 1)
        BugFlight = (9, 2)
        Flight = (9, 3)
        FourArmed = (9, 4)
        SnapChomp = (9, 5)
        SnapChompHit = (9, 6)
        Ultimate = (9, 7)

        class Melee:
            Melee1 = (9, 8)
            Melee2 = (9, 9)
            Melee3 = (9, 10)
            Melee4 = (9, 11)

        FlightLoop = (9, 12)

    class DefenseAttorney:
        DeadlySentence = (10, 1)
        Execution = (10, 2)
        ExecutionHit1 = (10, 3)
        ExecutionHit2 = (10, 4)
        ExecutionHit3 = (10, 5)
        ExtendSwing = (10, 6)
        FinalJudgement = (10, 7)
        FinalJudgementHit = (10, 8)
        Grapple = (10, 9)
        JusticeServed = (10, 10)
        JusticeServedHit = (10, 11)
        TwirlingStrikes = (10, 12)
        Ultimate = (10, 13)

        class Dodge:
            Dodge1 = (10, 14)
            Dodge2 = (10, 15)
            Dodge3 = (10, 16)
            Dodge4 = (10, 17)
            Dodge5 = (10, 18)

        Verdict = (10, 19)
        TripleSentence = (10, 20)
        TripleSentenceHit = (10, 21)
        JudgeReach = (10, 22)
        JudgeReachHit = (10, 23)
        JudgeReachHit2 = (10, 24)
        GavelThrow = (10, 25)

        class Melee:
            Melee1 = (10, 26)
            Melee2 = (10, 27)
            Melee3 = (10, 28)
            Melee4 = (10, 29)

        class Melee2:
            Melee1 = (10, 30)  # dunno what these are for
            Melee2 = (10, 31)
            Melee3 = (10, 32)
            Melee4 = (10, 33)
            Chase = (10, 34)

        JudgeReach2 = (10, 35)
        PressingCharges = (10, 36)
        Pancake = (10, 37)

    class StarRage:
        GarudaRebound = (11, 1)
        GarudaStab = (11, 2)
        GarudaStabHit = (11, 3)
        MassBreaker = (11, 4)
        RisingStar = (11, 5)
        Ultimate = (11, 6)

        class MeleeOld:
            Melee1 = (11, 7)
            Melee2 = (11, 8)
            Melee3 = (11, 9)
            Melee4 = (11, 10)

        class Melee:
            Melee1 = (11, 30)  # again, dunno what these are for
            Melee2 = (11, 31)
            Melee3 = (11, 32)
            Melee4 = (11, 33)

    class Heian:
        Chant = (12, 1)
        Dismantle = (12, 2)
        FlameArrow = (12, 3)
        Kamutoke = (12, 4)
        MalevolentShrine = (12, 5)
        WCS = (12, 6)
        Arms = (12, 7)
        ChantArms = (12, 8)

    class CursedPartners:
        ResoluteSlash = (13, 1)
        Revolve = (13, 2)
        SeveringPath = (13, 3)
        Sheath = (13, 4)
        Veilstep = (13, 5)
        VeilstepDive = (13, 6)
        SeveringPathAir = (13, 7)
        RevolveReaction = (13, 8)
        YutaBeam = (13, 9)
        Launch = (13, 10)
        Ultimate = (13, 11)
        JacobLadder = (13, 12)
        JacobLadderTarget = (13, 13)
        ElbowBeatdown = (13, 14)
        ElbowBeatdownTarget = (13, 15)
        RunSlash = (13, 16)
        CursedSpeech = (13, 17)

        class Melee:
            Melee1 = (13, 18)
            Melee2 = (13, 19)
            Melee3 = (13, 20)
            Melee4 = (13, 21)
            Chase = (13, 22)
            Up = (13, 23)
            Down = (13, 24)

        SeveringSwing = (13, 25)
        Outburst = (13, 26)
        QuickdrawAerial = (13, 27)
        SecondWind = (13, 28)
        EnergyRipple = (13, 29)

        class MeleeUlt:
            Melee1 = (13, 30)
            Melee2 = (13, 31)
            Melee3 = (13, 32)
            Melee4 = (13, 33)

        Ultimate2 = (13, 34)
        SeveringPathSwordAir = (13, 35)
        LaunchGround = (13, 36)
        LaunchGroundMelee = (13, 37)
        RunPierce = (13, 38)

        class Dodges:
            Dodge1 = (13, 39)
            Dodge2 = (13, 40)
            Dodge3 = (13, 41)
            Dodge4 = (13, 42)
            Dodge5 = (13, 43)

        Domain1 = (13, 44)
        Domain2 = (13, 45)
        Grab = (13, 46)
        ResoluteSlashTarget = (13, 47)
        ThirdWheel = (13, 48)
        Throw = (13, 49)

    class AspiringMangaka:
        Despair = (14, 1)
        EyeCatch = (14, 2)
        ShutUp = (14, 3)
        ShutUpVictim = (14, 4)
        Sacrilegious = (14, 5)
        SacrilegiousHit = (14, 6)
        Ultimate = (14, 7)
        UltimateHit = (14, 8)
        UltimateAfter = (14, 9)
        Mark = (14, 10)

        class Melee:
            Melee1 = (14, 11)
            Melee2 = (14, 12)
            Melee3 = (14, 13)
            Melee4 = (14, 14)
            Up = (14, 15)
            Melee1New = (14, 16)
            Melee2New = (14, 17)
            Melee3New = (14, 18)
            Melee4New = (14, 19)
            UpNew = (14, 20)

    class PuppetMaster:
        BoostOnStart = (15, 1)
        BoostOnEnd = (15, 2)
        BoostOnTarget = (15, 3)
        UltraSpin = (15, 4)
        UltraSpinHit = (15, 5)
        UltraCannon = (15, 6)

        class PuppetBarrage:
            User = (15, 7)
            Grab = (15, 8)
            Kick = (15, 9)

        class Offloads:
            FunnyFall = (15, 10)
            SmoothLanding1 = (15, 11)
            SmoothLanding2 = (15, 12)
            BackSlide = (15, 13)
            SupermanLanding = (15, 14)
            ArmsFlyIn = (15, 15)

        BoostOn = (15, 16)
        BoostOnHit = (15, 17)
        HeatEmission = (15, 18)
        MiracleCannon = (15, 19)
        PigeonViola = (15, 20)
        AbsoluteDestructionOLD = (15, 21)

        class Absolute:
            GunShot = (15, 22)
            Kick = (15, 23)
            JumpCrouch = (15, 24)
            Stagger = (15, 25)
            Spawn = (15, 26)
            UltEnd = (15, 27)
            # absolute stuff moved here
            DropKick = (15, 39)
            Eject = (15, 40)
            EjectHit = (15, 41)
            EjectTarget = (15, 42)
            StaggerPunishMech = (15, 43)
            StaggerPunishPunisher = (15, 44)

        class Melee:
            Melee1 = (15, 28)
            Melee2 = (15, 29)
            Melee3 = (15, 30)
            Melee4 = (15, 31)
            AltMelee1 = (15, 32)
            AltMelee2 = (15, 33)
            AltMelee3 = (15, 34)
            AltMelee4 = (15, 35)
            Up = (15, 36)

        AbsoluteDestruction = (15, 37)
        AbsoluteDestructionAir = (15, 38)
        # absolute stuff moved up
        MiracleCannonOneYear = (15, 45)

    class HeadOfTheHei:
        Bleedout = (16, 1)
        BleedoutHit = (16, 2)
        CursoryImpact = (16, 3)
        DecisiveStrike = (16, 4)
        DecisiveStrikeHit = (16, 5)
        Flicker = (16, 6)
        ProjectionBreaker = (16, 7)
        Ultimate = (16, 8)
        UltimateHit = (16, 9)
        TopSpeed = (16, 10)
        FlashFreezing = (16, 11)
        TendrilGrab = (16, 12)
        MoonPalace = (16, 13)
        Acceleration = (16, 14)

        class Melee:
            Melee1 = (16, 15)
            Melee2 = (16, 16)
            Melee3 = (16, 17)
            Melee4 = (16, 18)
            # other melee stuff moved here
            Melee4Frame = (16, 23)
            Down = (16, 24)
            Up = (16, 25)

        class Melee2:
            Melee1 = (16, 19)
            Melee2 = (16, 20)
            Melee3 = (16, 21)
            Melee4 = (16, 22)

        # other melee stuff moved up
        OldProjectionBreaker = (16, 26)

    class Salaryman:
        CleavingWhirlwind = (17, 1)
        SeveranceKick = (17, 2)
        BluntCut = (17, 3)
        Stabilize = (17, 4)
        StabilizeTarget = (17, 5)
        StabilizeTargetShort = (17, 6)

        class RatioBreaker:
            RatioBreak1 = (17, 7)
            RatioBreak2 = (17, 8)
            RatioBreak3 = (17, 9)
            RatioBreak4 = (17, 10)

        RatioBreakStun = (17, 11)
        Ultimate = (17, 12)

        class Melee:
            Melee1 = (17, 13)
            Melee2 = (17, 14)
            Melee3 = (17, 15)
            Melee4 = (17, 16)
            Up = (17, 17)
            Down = (17, 18)

        class MeleeUlt:
            Melee1 = (17, 19)
            Melee2 = (17, 20)
            Melee3 = (17, 21)
            Melee4 = (17, 22)
            # meleeult/down moved here
            Down = (17, 28)

        Sharpen = (17, 23)
        Interrogate = (17, 24)
        InterrogateHit = (17, 25)
        InterrogateFinalHit = (17, 26)
        Collapse = (17, 27)
        # meleeult/down moved up
        UltimateOld = (17, 29)
        UltimateVariant = (17, 30)

    class MonkeyKid:
        Kamehameha = (18, 1)
        KiSpam = (18, 2)
        StaffExtend = (18, 3)
        StaffUppercut = (18, 4)
        Ultimate = (18, 5)

        class Melee:
            Melee1 = (18, 6)
            Melee2 = (18, 7)
            Melee3 = (18, 8)
            Melee4 = (18, 9)

        class MeleeUlt:
            Chase = (18, 10)
            Down = (18, 11)
            Up = (18, 12)
            Melee1 = (18, 13)
            Melee2 = (18, 14)
            Melee3 = (18, 15)
            Melee4 = (18, 16)

        M2Downslam = (18, 17)

    class LuckyCoward:
        Ambush = (19, 1)
        Stinger = (19, 2)
        Backstab = (19, 3)
        BackstabTargetBack = (19, 4)
        BackstabTargetFront = (19, 5)
        Trip = (19, 6)
        CheapShot = (19, 7)
        DirtyPlay = (19, 8)

        class Hand:
            JawbreakerHit = (19, 9)
            JawbreakerVictim = (19, 10)
            # new hand stuff moved here
            AnkleCutter = (19, 25)
            HighTime = (19, 26)
            Jawbreaker = (19, 27)
            Spin = (19, 28)
            SpinHit = (19, 29)
            SpinMiss = (19, 30)

        class Melee:
            Melee1 = (19, 11)
            Melee2 = (19, 12)
            Melee3 = (19, 13)
            Melee4 = (19, 14)
            Melee4Victim = (19, 15)
            MeleeChase = (19, 16)
            SwordChase = (19, 17)
            Up = (19, 18)
            Down = (19, 19)

        Taunt1 = (19, 20)
        Taunt2 = (19, 21)
        Taunt3 = (19, 22)
        Taunt4 = (19, 23)
        BackstabFinisher = (19, 24)
        # new hand stuff moved to top
        SwordCatch = (19, 31)
        SwordJump = (19, 32)

    class CrowCharmer:
        BirdCall = (20, 1)
        BirdHold = (20, 2)
        Bounding = (20, 3)
        BoundingVictim = (20, 4)
        Circling = (20, 5)
        CirclingVictim = (20, 6)
        CirclingVictimFinisher = (20, 7)
        Flock = (20, 8)
        GlidingFlight = (20, 9)
        GlidingFlightVictim = (20, 10)
        ImpetusUpdraft = (20, 11)

        class Melee:
            Melee1 = (20, 12)
            Melee2 = (20, 13)
            Melee3 = (20, 14)
            Melee4 = (20, 15)
            Up = (20, 16)
            Down = (20, 17)
            Chase = (20, 18)

        ImpetusNew = (20, 19)
        Murmurate = (20, 20)
        Teleport = (20, 21)
        Ultimate = (20, 22)
        UltimateCrow = (20, 23)

    class DisasterPlants:
        BudShot = (21, 1)
        DefenseResponse = (21, 2)
        FlowerField = (21, 3)
        RootSwarm = (21, 4)
        SurgingThorns = (21, 5)

        class Melee:
            Melee1 = (21, 6)
            Melee2 = (21, 7)
            Melee3 = (21, 8)
            Melee4 = (21, 9)
            Chase = (21, 10)

        class MeleeUlt:
            Melee1 = (21, 11)
            Melee2 = (21, 12)
            Melee3 = (21, 13)
            Melee4 = (21, 14)

        Empower = (21, 15)
        Ultimate = (21, 16)
        Domain = (21, 17)
        CursedBuds = (21, 18)
        Beam = (21, 19)
        Arm = (21, 20)
        CursedBudsTree = (21, 21)
        CursedBudsTreeSmall = (21, 22)
        EvilTreeThrow = (21, 23)
        RootRampage = (21, 24)
        RootSurf = (21, 25)
        UltimateOld = (21, 26)

    class TrueCannon:
        Appetizer = (22, 1)
        GraniteBlast = (22, 2)
        HadNoIdea = (22, 3)
        HadNoIdeaHit = (22, 4)
        Recovery = (22, 5)
        Recovery2 = (22, 6)
        SecondHelping = (22, 7)
        ThisDessert = (22, 8)
        ThisDessertHit = (22, 9)
        Ultimate = (22, 10)
        Unsatisfied = (22, 11)
        WhatAreYouAfter = (22, 12)
        WhatAreYouAfterHit = (22, 13)

        class Melee:
            Chase = (22, 14)
            Melee3_2 = (22, 15)

        WerentInvited = (22, 16)
        Recovery3 = (22, 17)

    class BlackDeath:
        FesteringStrikes = (23, 1)
        Detach = (23, 2)
        Reattach = (23, 3)
        ChokeholdHit = (23, 4)
        ChokeholdVictim = (23, 5)
        EarthenTrance = (23, 6)
        RoachSwarm = (23, 7)

        class Melee:
            Melee1 = (23, 8)
            Melee2 = (23, 9)
            Melee3 = (23, 10)
            Melee4 = (23, 11)
            # other melee stuff moved here
            Down = (23, 19)
            Chase = (23, 20)

        class MeleeDetach:
            Melee1 = (23, 12)
            Melee2 = (23, 13)
            Melee3 = (23, 14)
            Melee4 = (23, 15)
            # other meleedetach stuff moved here
            Chase = (23, 21)

        Parthenogenesis = (23, 16)
        Eat = (23, 17)
        EatVictim = (23, 18)
        # other melee stuff moved up
        # other meleedetach stuff moved up
        Chokehold = (23, 22)
        ChokeholdHitArms = (23, 23)
        ChokeholdHitArms_Punch = (23, 24)
        EarthenTranceArms = (23, 25)
        EarthenTranceNPC = (23, 26)
        EatArms = (23, 27)
        FesteringStrikesArms = (23, 28)
        OldEat = (23, 29)
        OldEatArms = (23, 30)
        OldEatVictim = (23, 31)
        ParthenogenesisArms = (23, 32)

    class Register:
        GushingWound = (24, 1)
        Homerun = (24, 2)
        Littering = (24, 3)
        Coupon = (24, 4)
        PianoDrop = (24, 5)
        GarageSale = (24, 6)
        BluntTrauma = (24, 7)
        BluntTraumaHit = (24, 8)
        Discard = (24, 9)

        class Melee:
            Melee1 = (24, 10)
            Melee2 = (24, 11)
            Melee3 = (24, 12)
            Melee4 = (24, 13)

        class Drone:
            DroneStrikeStart = (24, 14)

        PoleVault = (24, 15)
        Fleche = (24, 16)
        SpeedCrash = (24, 17)
        SpeedCrashHit = (24, 18)
        Ultimate = (24, 19)
        Arson = (24, 20)
        Mayhem = (24, 21)
        RoadRage = (24, 22)
        BigMoves = (24, 23)
        A132SquareFootTwoStoryHouse = (24, 24)  # cant start it with a number
        FlecheAerial = (24, 25)
        OrbitalStrike = (24, 26)

    class SkyBender:
        class Melee:
            Melee1 = (25, 1)
            Melee2 = (25, 2)
            Melee3 = (25, 3)
            Melee4 = (25, 4)
            # melee/chase moved here
            Chase = (25, 11)

        BlindRage = (25, 5)
        BlindRageHit = (25, 6)
        ThinIceBreaker = (25, 7)
        ThinIceBreaker2 = (25, 8)
        SkyDistortion = (25, 9)
        Ultimate = (25, 10)
        # melee/chase moved up
        SkyVeil = (25, 12)
        Turbulence = (25, 13)
        BlindRageFinish = (25, 14)

        class Melee2:
            Melee1 = (25, 15)
            Melee2 = (25, 16)
            Melee3 = (25, 17)
            Melee4 = (25, 18)
            Chase = (25, 19)  # identical to melee/chase?

        ThinIceBreaker2Sky = (25, 20)
        ThinIceBreakerHit = (25, 21)

    class HiredHunter:
        class SSK:
            Melee1 = (26, 1)
            Melee2 = (26, 2)
            Melee3 = (26, 3)
            Down = (26, 4)
            Up = (26, 5)
            Chase = (26, 6)
            # SSK stuff moved here
            Debilitate = (26, 29)
            DebilitateVictim = (26, 30)
            Flourish = (26, 31)
            FlourishVictim = (26, 32)
            FlourishWrath = (26, 33)
            Greed = (26, 34)
            Pride = (26, 35)
            PrideVictim = (26, 36)
            WrathVictimL1 = (26, 37)
            WrathVictimL2 = (26, 38)
            WrathVictimLast = (26, 39)
            WrathVictimR1 = (26, 40)
            WrathVictimR2 = (26, 41)
            WrathVictimSlash = (26, 42)
            # SSK stuff moved here
            Crosscut = (26, 59)
            GreedVictim = (26, 60)

        class ISOH:
            Melee1 = (26, 7)
            Melee2 = (26, 8)
            Melee3 = (26, 9)
            Melee4 = (26, 10)
            Down = (26, 11)
            Up = (26, 12)
            Chase = (26, 13)
            # ISOH stuff moved here
            Rupture = (26, 26)
            RuptureHit = (26, 27)
            Transcend = (26, 28)
            # ISOH stuff moved here
            AirSpecial = (26, 52)
            Assasination = (26, 53)
            AssasinationHit = (26, 54)
            AssasinationPunchHit = (26, 55)
            AssasinationBackHit = (26, 56)
            Nirvana = (26, 57)
            Samsara = (26, 58)

        class COATM:
            Melee1 = (26, 14)
            Melee2 = (26, 15)
            Melee3 = (26, 16)
            Melee4 = (26, 17)
            Down = (26, 18)
            Up = (26, 19)
            Chase = (26, 20)
            Lasso = (26, 21)
            LassoBroken = (26, 22)
            Whiplash = (26, 23)
            WhiplashSpin = (26, 24)
            WhiplashVariant = (26, 25)
            # COATM stuff moved here
            Arrogance = (26, 50)
            NimbleStrike = (26, 51)

        # ISOH stuff moved up
        # SSK stuff moved up

        class Stance:
            COATMIdle = (26, 43)
            COATMEquip = (26, 44)
            COATMUnequip = (26, 45)
            ISOHEquip = (26, 46)
            ISOHUnequip = (26, 47)
            SSKEquip = (26, 48)
            SSKUnequip = (26, 49)

            COATMAerial = (26, 61)
            ISOHAerial = (26, 62)
            SSKAerial = (26, 63)

        # COATM stuff moved up
        # ISOH stuff moved up
        # SSK stuff moved up

    # TODO: include emotes
