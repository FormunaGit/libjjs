import base64
import json
import sys
from typing import Literal

from libjjs.utils import Properties

if sys.version_info >= (3, 14):
    from compression import zstd
else:
    from backports import zstd

from .defaults import CONDITIONS_DEFAULTS, NODE_DEFAULTS, PROPERTIES_DEFAULTS
from .types import GenericSkill
from .types import Properties as PropType


def _encode_value(value):
    """Encode infinity strings the way JJS does."""
    if isinstance(value, str) and value in ("inf", "-inf"):
        return {"m": None, "t": "numeric", "v": value}
    if isinstance(value, list):
        return [_encode_value(v) for v in value]
    if isinstance(value, dict):
        return {k: _encode_value(v) for k, v in value.items()}
    return value


class Character:
    def __init__(self, no_minify: bool = False):
        """Initialize a Character instance.

        :param no_minify: Skip removing defaults in properties, nodes and conditions. Can make codes way bigger.
        """
        self.no_minify = no_minify
        self.raw: list[GenericSkill] = []
        self.create = self.CreateHelper(self)

    def create_raw_skill(self, skill_data: GenericSkill):
        """Add raw JSON to the character. Not recommended, just use libjjs.nodes...

        :param skill_data: The skill data to add, in a JSON string
        """
        self.raw.append(skill_data)

    def export_raw(self) -> str:
        """Export the character as a raw JSON string."""
        return json.dumps(self.raw, separators=(",", ":"))

    def export_character_code(self) -> str:
        """Export the character as a JJS-compatible character code."""
        zstd_encoded = zstd.compress(self.export_raw().encode("utf-8"))
        base64_encoded = base64.b64encode(zstd_encoded)
        return base64_encoded.decode("utf-8")

    class CreateHelper:
        def __init__(self, character):
            self.character = character

        @staticmethod
        def _is_hidden(skill: GenericSkill) -> bool:
            try:
                data = json.loads(skill["DATA"])
                props = data.get("Prop") or {}
                return bool(props.get("AWK") or props.get("AWK2"))
            except (json.JSONDecodeError, KeyError, TypeError, AttributeError):
                return False

        @staticmethod
        def _strip_defaults(items: list[dict] | None, defaults_by_name: dict) -> list[dict]:
            """Remove fields whose value is the node's default value."""
            cleaned = []
            for item in items or []:
                defaults = defaults_by_name.get(item.get("K_NAME"), {})
                cleaned.append({
                    k: v
                    for k, v in item.items()
                    if k == "K_NAME" or k not in defaults or defaults[k] != v
                })
            return cleaned

        def _build_data(
            self,
            line: list[dict],
            properties: PropType | None = None,
            conditions: list[dict] | None = None,
            branches: dict[str, dict] | None = None,
        ) -> str:
            # remove branch only thing
            props = {
                k: v for k, v in (properties or {}).items() if k != "PARALLEL"
            }
            if self.character.no_minify:
                clean_props = props
                clean_line = line
                clean_conds = conditions or []
            else:
                # remove default properties, nodes and conditions
                clean_props = {
                    k: v
                    for k, v in props.items()
                    if k not in PROPERTIES_DEFAULTS or PROPERTIES_DEFAULTS[k] != v
                }
                clean_line = self._strip_defaults(line, NODE_DEFAULTS)
                clean_conds = self._strip_defaults(conditions, CONDITIONS_DEFAULTS)

            data: dict[str, object] = {
                "Line": clean_line,
                "Prop": clean_props or [],
                "Req": clean_conds,
            }
            # branches stay unminified, like real JJS codes
            if branches:
                clean_branches: dict[str, dict[str, object]] = {}
                for name, branch_data in branches.items():
                    branch: dict[str, object] = {
                        "Line": branch_data["nodes"],
                        "Req": branch_data.get("conditions") or [],
                    }
                    if branch_data.get("properties"):
                        # full properties, so JJS does not reset inherited ones
                        branch["Prop"] = branch_data["properties"]
                    clean_branches[name] = branch
                data["Branch"] = clean_branches

            return json.dumps(_encode_value(data), separators=(",", ":"))

        def _create(
            self,
            kind: Literal["SKILL", "SPECIAL", "MELEE", "CHASE", "AWAKENING"],
            name: str,
            line: list[dict],
            cooldown: float = 0,
            key: int | None = None,
            add: bool = False,
            tooltip: str | None = None,
            duration: int | None = None,
            delay: int | None = None,
            color: str | None = None,
            properties: PropType | None = None,
            conditions: list[dict] | None = None,
            branches: dict[str, dict] | None = None,
        ):
            data: dict[str, object] = {
                "NAME": name,
                "DATA": self._build_data(line, properties, conditions, branches),
                "K_NAME": kind,
            }
            if kind == "SKILL":
                if cooldown is not None:
                    data["COOLDOWN"] = cooldown
                data["KEY"] = (
                    key
                    if key is not None
                    else sum(
                        1
                        for s in self.character.raw
                        if s.get("K_NAME") == "SKILL" and not self._is_hidden(s)
                    )
                    + 1
                )
                if add:
                    data["ADD"] = add
                if tooltip:
                    data["TOOL TIP"] = tooltip
            elif kind in ("SPECIAL", "CHASE"):
                if cooldown is not None:
                    data["COOLDOWN"] = cooldown
            elif kind == "AWAKENING":
                if duration is not None:
                    data["DURATION"] = duration
                if delay is not None:
                    data["DELAY"] = delay
                if color is not None:
                    data["COLOR"] = color
            self.character.create_raw_skill(data)

        def skill(
            self,
            name: str,
            line: list[dict],
            cooldown: float = 0,
            key: int | None = None,
            add: bool = False,
            tooltip: str | None = None,
            properties: PropType | None = None,
            conditions: list[dict] | None = None,
            branches: dict[str, dict] | None = None,
        ):
            """Create a normal skill for the character.

            :param name: The name of the skill.
            :param line: A list of skill nodes. Use `libjjs.nodes` to create these.
            :param cooldown: The cooldown time of the skill in seconds.
            :param key: The key of the skill. Leave empty to auto-assign.
            :param add: No idea what this does. If you do know, please write documentation here.
            :param tooltip: The little text below the name of the skill.
            :param properties: The properties of the skill. Use `libjjs.Properties()` for these.
            :param conditions: The conditions of the skill. Use `libjjs.conditions` for these.
            :param branches: The branches of the skill. Use `libjjs.Branch()` to create these.
            """
            self._create(
                "SKILL",
                name,
                line,
                cooldown=cooldown,
                key=key,
                add=add,
                tooltip=tooltip,
                properties=properties or Properties(),
                conditions=conditions,
                branches=branches,
            )

        def special(
            self,
            name: str,
            line: list[dict],
            cooldown: float = 0,
            properties: PropType | None = None,
            conditions: list[dict] | None = None,
            branches: dict[str, dict] | None = None,
        ):
            """Create a special for the character.

            :param name: The name of the special.
            :param line: A list of skill nodes. Use `libjjs.nodes` to create these.
            :param cooldown: The cooldown time of the special in seconds.
            :param properties: The properties of the special. Use `libjjs.Properties()` for these.
            :param conditions: The conditions of the special. Use `libjjs.conditions` for these.
            :param branches: The branches of the special. Use `libjjs.Branch()` to create these.
            """
            self._create(
                "SPECIAL",
                name,
                line,
                cooldown=cooldown,
                properties=properties,
                conditions=conditions,
                branches=branches,
            )

        def melee(
            self,
            name: str,
            line: list[dict],
            properties: PropType | None = None,
            conditions: list[dict] | None = None,
            branches: dict[str, dict] | None = None,
        ):
            """Create a melee for the character.

            :param name: The name of the melee.
            :param line: A list of skill nodes. Use `libjjs.nodes` to create these.
            :param properties: The properties of the melee. Use `libjjs.Properties()` for these.
            :param conditions: The conditions of the melee. Use `libjjs.conditions` for these.
            :param branches: The branches of the melee. Use `libjjs.Branch()` to create these.
            """
            self._create(
                "MELEE",
                name,
                line,
                properties=properties,
                conditions=conditions,
                branches=branches,
            )

        def chase(
            self,
            name: str,
            line: list[dict],
            cooldown: float = 0,
            properties: PropType | None = None,
            conditions: list[dict] | None = None,
            branches: dict[str, dict] | None = None,
        ):
            """Create a chase/dash for the character.

            :param name: The name of the chase.
            :param line: A list of skill nodes. Use `libjjs.nodes` to create these.
            :param cooldown: The cooldown time of the chase in seconds.
            :param properties: The properties of the chase. Use `libjjs.Properties()` for these.
            :param conditions: The conditions of the chase. Use `libjjs.conditions` for these.
            :param branches: The branches of the chase. Use `libjjs.Branch()` to create these.
            """
            self._create(
                "CHASE",
                name,
                line,
                cooldown=cooldown,
                properties=properties,
                conditions=conditions,
                branches=branches,
            )

        def awakening(
            self,
            name: str,
            line: list[dict],
            duration: int | None = None,
            delay: int | None = None,
            color: str | None = None,
            properties: PropType | None = None,
            conditions: list[dict] | None = None,
            branches: dict[str, dict] | None = None,
        ):
            """Create an awakening for the character.

            :param name: The name of the awakening.
            :param line: A list of skill nodes. Use `libjjs.nodes` to create these.
            :param duration: The awakening's duration in seconds.
            :param delay: No idea what this does. If you do know, please write documentation here.
            :param color: The awakening's color. (R, G, B)
            :param properties: The properties of the awakening. Use `libjjs.Properties()` for these.
            :param conditions: The conditions of the awakening. Use `libjjs.conditions` for these.
            :param branches: The branches of the awakening. Use `libjjs.Branch()` to create these.
            """
            self._create(
                "AWAKENING",
                name,
                line,
                duration=duration,
                delay=delay,
                color=color,
                properties=properties,
                conditions=conditions,
                branches=branches,
            )
