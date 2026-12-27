from typing import get_args

from libjjs import Character, nodes
from libjjs.types import Skills

test = Character()

test.create.skill(
    "Skills",
    [nodes.SKILL(skill) for skill in get_args(Skills)],
)

print(test.export_character_code())
