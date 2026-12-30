from collections.abc import Sequence
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from libjjs.character import Character

from .types import (
    AIBehavior,
    AttackType,
    BaseCharacter,
    BodyParts,
    EasingDirections,
    EasingStyles,
    Effects,
    EmissionDirection,
    NPCAction,
    Number,
    ParticleFlipbookModes,
    ParticleOrientations,
    ParticleShapes,
    Skills,
    Specials,
    States,
)


def WAIT(TIME: float = 1):
    """Wait a duration of time before continuing.

    :param TIME: (number) How many seconds to delay the next NODE by.
    """
    return {"K_NAME": "WAIT", "TIME": TIME}


def SKILL(
    move: Skills = "Divergent Fist",
    speed: float = 1,
    cancel_last: bool = False,
    enable_variants: bool = True,
    hold_for: float = 0,
    start: float = 0,
):
    """Run a base moveset skill.

    :param move: The skill to run.
    :param speed: Multiplier of the Skill's speed.
    :param cancel_last: Cancels the previous NODE if set to true.
    :param enable_variants: Enable variants instead of only using the base variant.
    :param hold_for: How many seconds to hold the skill for. Only applicable to holdable skills, such as Max Elephant.
    :param start: Where to begin the Skill from, starting at 0 seconds.
    """
    return {
        "K_NAME": "SKILL",
        "MOVE": move,
        "SPEED": speed,
        "START": start,
        "HOLD FOR": hold_for,
        "ENABLE VARIANTS": enable_variants,
        "CANCEL LAST": cancel_last,
    }


def SPECIAL(
    special: Specials = "Limitless",
    speed: float = 1,
    cancel_last: bool = False,
    enable_variants: bool = True,
):
    """Run a base moveset special skill.

    :param special: The special skill to run.
    :param speed: Multiplier of the Skill's speed.
    :param cancel_last: Cancels the previous NODE if set to true.
    :param enable_variants: Enable variants instead of only using the base variant.
    """
    return {
        "K_NAME": "SPECIAL",
        "SPEC": special,
        "SPEED": speed,
        "ENABLE VARIANTS": enable_variants,
        "CANCEL LAST": cancel_last,
    }


# ANIM_USE seems to be in [character#, anim#] format, so this is gojo's hollowpurple
# hollow purple is the default cuz its [1,1] i guess
# use types.Animations tho pls
def ANIMATION(
    animation: tuple[float, float] | str = (1, 1),
    start: float = 0,
    end: float = 10,  # non-default, but whatever (ingame default changes per animation)
    looped: bool = False,
    speed: float = 1,
    fade_in: float = 0.1,
    fade_out: float = 0,
    last_hit: float = -1,
):
    """Play an animation.

    :param animation: The animation to play, use types.Animations for definitions. It must be an [group, index] pair from the animation picker, or an animation name string like "Finger Wag" for emotes.
    :param start: The start time of the animation.
    :param end: The end time of the animation.
    :param looped: Loop the animation as long as the skill is active.
    :param speed: Multiplier of the Animation's speed.
    :param fade_in: How fast the Animation should fade in, in seconds.
    :param fade_out: How fast the Animation should fade out, in seconds.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    """
    if isinstance(animation, str):
        anim_use: list[float] | str = animation
    elif (
        not isinstance(animation, Sequence)
        or isinstance(animation, bytes)
        or len(animation) != 2
    ):
        raise ValueError(
            "animation must be a (group, index) pair, like types.Animations values "
            "or the [group, index] shown in the in-game animation picker, or an "
            'emote animation name like "Finger Wag"'
        )
    else:
        anim_use = [animation[0], animation[1]]
    return {
        "K_NAME": "ANIM",
        "ANIM_USE": anim_use,
        "PREVIEW": [start, end],
        "SPEED": speed,
        "FADE IN": fade_in,
        "FADE OUT": fade_out,
        "LAST HIT": last_hit,
        "LOOPED": looped,
    }


def SOUND(
    id: int = 12222253,
    speed: float = 1,
    volume: float = 0.5,
    start: float = 0,
    end: float = 500,
    fade_in: float = 0,
    fade_out: float = 0,
    cancel: bool = False,
    global_: bool = False,
    client_sided: bool = False,
    last_hit: float = -1,
    projectile_tag: str = "nil",
):
    """Play a sound effect.

    :param id: The sound's AssetID.
    :param speed: Multiplier of the Sound's playback speed.
    :param volume: Multiplier of the Sound's volume.
    :param start: Where to begin the Sound from, starting at 0 seconds.
    :param end: Where to end the Sound at, in seconds.
    :param fade_in: How fast the Animation should fade in, in seconds.
    :param fade_out: How fast the Animation should fade out, in seconds.
    :param cancel: Cancels all currently playing Sound NODEs.
    :param global_: Disables 3D falloff, playing the sound at the same volume for everyone.
    :param client_sided: Runs the sound only for the target's client.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    :param projectile_tag: The name of a projectile's tag. If matched with an existing projectile, the sound follows the projectile.
    """
    return {
        "K_NAME": "SFX",
        "ID": id,
        "SPEED": speed,
        "VOLUME": volume,
        "START": start,
        "END": end,
        "FADE IN": fade_in,
        "FADE OUT": fade_out,
        "CANCEL": cancel,
        "GLOBAL": global_,
        "CLIENT SIDED": client_sided,
        "LAST HIT": last_hit,
        "PROJECTILE TAG": projectile_tag,
    }


def VELOCITY(
    force: tuple[float, float, float] = (0, 0, 0),
    time: float | Literal["inf"] = 0,
    fade: bool = False,
    track: bool = False,
    last_hit: float = -1,
    ragdoll: float = 0,
    true_ragdoll: bool = False,
    relative_from_branch: bool = False,
):
    """Apply a force to a character.

    :param force: The direction where force should be applied towards. Higher values = bigger force (X, Y, Z)
    :param time: How long the force should be active for.
    :param fade: The force linearly fades to 0,0,0 over time,
    :param track: Force direction tracks the torso's orientation during the entire duration of the NODE.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    :param ragdoll: If the value is above 0, ragdolls for (value) seconds.
    :param true_ragdoll: Disables ragdoll cancel.
    :param relative_from_branch: Force direction is relative to the Branch origin.
    """
    return {
        "K_NAME": "VELO",
        "FORCE": f"{force[0]}, {force[1]}, {force[2]}",
        "TIME": time,
        "FADE": fade,
        "TRACK": track,
        "LAST HIT": last_hit,
        "RAGDOLL": ragdoll,
        "TRUE RAGDOLL": true_ragdoll,
        "RELATIVE FROM BRANCH": relative_from_branch,
    }


def CONNECT(
    signal: str = "Nothing",
    time: float | Literal["inf"] = 0.1,
    range: float | Literal["inf"] = "inf",
):
    """Emits a signal to Connect Blocks.

    :param signal: The block's signal.
    :param time: How long the signal should be active for, in seconds.
    :param range: Activation range for the signal, in studs.
    """
    return {"K_NAME": "CONNECT", "SIGNAL": signal, "TIME": time, "RANGE": range}


def HITBOX(
    position: tuple[float, float, float] = (0, 0, 4),
    rotation: tuple[float, float, float] = (0, 0, 0),
    size: tuple[float, float, float] = (6, 6, 6),
    stun: float = 1,
    stun_anim: bool = False,
    ignore_wakeup: bool = False,
    damage: float = 1,
    debree: int = 0,
    attack_type: AttackType = "Melee",
    blockable: bool = True,
    blockable_360: bool = False,
    cancel_enemy: bool = True,
    clear_knockback: bool = False,
    can_kill: bool = True,
    hit_ragdoll: bool = False,
    hit_user: bool = False,
    single_target: bool = True,
    branch: str = "nil",
    branch_target: str = "nil",
    branch_finisher: str = "nil",
    projectile_tag: str = "nil",
    link_user: float = 0,
):
    """Create a hitbox.

    :param position: The hitbox's position, the origin being the player's center. (X, Y, Z)
    :param rotation: The hitbox's rotation, relative to the player's orientation. (X, Y, Z)
    :param size: The size of the hitbox. (X, Y, Z)
    :param stun: How long the stun on hit should last for, in seconds.
    :param stun_anim: Plays a generic stun animation on the hit target.
    :param ignore_wakeup: Ignore the wakeup stun immunity (disable for accurate M1s).
    :param damage: How much damage should be dealt on hit.
    :param debree: If not 0, causes destruction. The value determines the Debree Fidelity, which is 2 by default. Negative values don't spawn debree.
    :param attack_type: The hitbox's attack type.
    :param blockable: The hitbox is blockable from the front.
    :param blockable_360: The hitbox is blockable regardless of orientation.
    :param cancel_enemy: Cancels the hit target(s).
    :param clear_knockback: Clears hit target(s) velocity, also cancelling their ragdoll.
    :param can_kill: The hitbox can kill the hit target(s). If disabled, the target(s) cannot receive more damage than their current health.
    :param hit_ragdoll: The hitbox can hit ragdolls.
    :param hit_user: The hitbox can hit the user of the skill.
    :param single_target: The hitbox can only kill one target.
    :param branch: Proceed to a BRANCH on hit.
    :param branch_target: Force the hit target(s) to proceed to a BRANCH.
    :param branch_finisher: Proceed to a BRANCH if the hit was fatal.
    :param projectile_tag: The name of a projectile's tag. If matched with an existing projectile, the hitbox's origin is set to the projectile's position.
    :param link_user: How long the hitbox is allowed to be hit, and transfers the attack to the user.
    """
    return {
        "K_NAME": "HITBOX",
        "POSITION": f"{position[0]}, {position[1]}, {position[2]}",
        "ROTATION": f"{rotation[0]}, {rotation[1]}, {rotation[2]}",
        "SIZE": f"{size[0]}, {size[1]}, {size[2]}",
        "STUN": stun,
        "STUN ANIM": stun_anim,
        "DAMAGE": damage,
        "DEBREE": debree,
        "ATTACK TYPE": attack_type,
        "BLOCKABLE": blockable,
        "360 BLOCK": blockable_360,
        "CANCEL ENEMY": cancel_enemy,
        "CLEAR KNOCKBACK": clear_knockback,
        "CAN KILL": can_kill,
        "HIT RAGDOLL": hit_ragdoll,
        "HIT USER": hit_user,
        "SINGLE TARGET": single_target,
        "BRANCH": branch,
        "BRANCH TARGET": branch_target,
        "BRANCH FINISHER": branch_finisher,
        "PROJECTILE TAG": projectile_tag,
        "IGNORE WAKEUP": ignore_wakeup,
        "LINK USER": link_user,
    }


def BRANCH(
    branch: str = "nil",
    random: str = "",  # TODO: make this a list of branches
    last_hit: float = -1,
):
    """Proceed to a BRANCH on hit.

    :param branch: The BRANCH the user shall proceed to.
    :param random: Randomly selects a BRANCH to proceed to any time this NODE is activated. Branch names are seperated by commas.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    """
    return {
        "K_NAME": "BRANCH",
        "BRANCH": branch,
        "RANDOM": random,
        "LAST HIT": last_hit,
    }


def VISUAL(
    effect: Effects = "Slash",
    amount: int = 1,
    texture: int = 0,
    color: str = "255, 255, 255",
    alt_color: str = "255, 255, 255",
    opacity: float = 0,
    alt_opacity: float = 0,
    position: tuple[float, float, float] = (0, 0, 0),
    alt_position: tuple[float, float, float] = (0, 0, 0),
    rotation: tuple[float, float, float] = (0, 0, 0),
    alt_rotation: tuple[float, float, float] = (0, 0, 0),
    size: float = 1,
    alt_size: float = 1,
    time: Number = 1,
    last_hit: float = -1,
    limb: BodyParts = "HumanoidRootPart",
    visual_tag: str = "nil",
    projectile_tag: str = "nil",
    run_on_server: bool = False,
    lock_to_part: bool = False,
    client_sided: bool = False,
    cancel_on_interrupt: bool = False,
    relative_from_branch: bool = False,
    can_collide: bool = False,
    easing_style: EasingStyles = "Linear",
    easing_direction: EasingDirections = "In",
    size_2: tuple[float, float, float] = (-1, -1, -1),
    alt_size_2: tuple[float, float, float] = (-1, -1, -1),
):
    """Play a visual effect.

    :param effect: The effect to play.
    :param amount: How many Effects to emit. If the selected Effect is "Mesh", the value of this property becomes the Mesh ID.
    :param texture: The effect's texture. Determined by an AssetID.
    :param color: The effect's color. (R, G, B)
    :param alt_color: The color to fade into over the course of the Effect's duration.
    :param opacity: The effect's transparency, with 0 being fully opaque and 1 being completely invisible.
    :param alt_opacity: The transparency to fade into.
    :param position: The effect's offset from the selected Limb. (X, Y, Z)
    :param alt_position: The offset to fade into.
    :param rotation: The effect's rotation. (X, Y, Z)
    :param alt_rotation: The rotation to fade into.
    :param size: Multiplier of the effect's size.
    :param alt_size: The size to fade into.
    :param time: How long the Effect should be active for. Alt (Property) use Time as the speed.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    :param limb: The body part to play the effect on or use as the effect's center.
    :param visual_tag: The name of the tag. Used by other VISUAL nodes to Cancel the effect, if the selected Effect is "Cancel"
    :param projectile_tag: The name of a projectile's tag. If matched with an existing projectile, the effect's origin (i.e. "Limb") is set to the projectile's position.
    :param run_on_server: Runs the effect serverside, recommended for weapons and such.
    :param lock_to_part: Visuals move with the selected limb instead of staying in same place.
    :param client_sided: Runs the effect only for the target's client.
    :param cancel_on_interrupt: Cancels the effect when the skill is interrupted. Requires VISUAL TAG.
    :param relative_from_branch: Body part is selected from the Branch origin.
    :param can_collide: Enables collision on the effect, making it tangible.
    :param easing_style: The easing style of the effect.
    :param easing_direction: The easing direction of the effect.
    :param size_2: Uniform sizing, only works for mesh and part related effects. Change to a positive vector to utilize. (X, Y, Z)
    :param alt_size_2: Uniform sizing, only works for mesh and part related effects. Change to a positive vector to utilize. (X, Y, Z)
    """
    return {
        "K_NAME": "VISUAL",
        "EFFECT": effect,
        "TIME": time,
        "POSITION": f"{position[0]}, {position[1]}, {position[2]}",
        "ROTATION": f"{rotation[0]}, {rotation[1]}, {rotation[2]}",
        "SIZE": size,
        "COLOR": color,
        "OPACITY": opacity,
        "ALT POSITION": f"{alt_position[0]}, {alt_position[1]}, {alt_position[2]}",
        "ALT ROTATION": f"{alt_rotation[0]}, {alt_rotation[1]}, {alt_rotation[2]}",
        "ALT SIZE": alt_size,
        "ALT COLOR": alt_color,
        "ALT OPACITY": alt_opacity,
        "TEXTURE": texture,
        "BODY PART": limb,
        "EASING STYLE": easing_style,
        "EASING DIRECTION": easing_direction,
        "PROJECTILE TAG": projectile_tag,
        "VISUAL TAG": visual_tag,
        "AMOUNT": amount,
        "RUN ON SERVER": run_on_server,
        "RELATIVE FROM BRANCH": relative_from_branch,
        "CANCEL ON INTERRUPT": cancel_on_interrupt,
        "CAN COLLIDE": can_collide,
        "LAST HIT": last_hit,
        "SIZE 2": f"{size_2[0]}, {size_2[1]}, {size_2[2]}",
        "ALT SIZE 2": f"{alt_size_2[0]}, {alt_size_2[1]}, {alt_size_2[2]}",
        "LOCK TO PART": lock_to_part,
        "CLIENT SIDED": client_sided,
    }


def _format_sequence(values: Sequence[float]) -> str:
    return ", ".join(str(v) for v in values)


def GRAB(
    limb: BodyParts = "HumanoidRootPart",
    target_limb: BodyParts = "HumanoidRootPart",
    position: tuple[float, float, float] = (0, 0, 0),
    rotation: tuple[float, float, float] = (0, 0, 0),
    time: Number = 1,
    last_hit: float = 1,
    relative_from_branch: bool = False,
):
    """Grab a target's limb.

    :param limb: Which one of your limbs to use for grabbing.
    :param target_limb: Which one of the target's limbs to grab.
    :param position: The TARGET LIMB's offset from LIMB. (X, Y, Z)
    :param rotation: The TARGET LIMB's rotation. (X, Y, Z)
    :param time: How long the Grab should be active for.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    :param relative_from_branch: Body part is selected from the Branch origin
    """
    return {
        "K_NAME": "GRAB",
        "BODY PART": limb,
        "BODY PART2": target_limb,
        "TIME": time,
        "POSITION": f"{position[0]}, {position[1]}, {position[2]}",
        "ROTATION": f"{rotation[0]}, {rotation[1]}, {rotation[2]}",
        "LAST HIT": last_hit,
        "RELATIVE FROM BRANCH": relative_from_branch,
    }


def PROJECTILE(
    projectile_tag: str = "nil",
    cancel_projectile: bool = False,
    id_check: bool = True,
    spawn_at_projectile_tag: str = "nil",
    position: tuple[float, float, float] = (0, 0, 0),
    rotation: tuple[float, float, float] = (0, 0, 0),
    size: tuple[float, float, float] = (6, 6, 6),
    speed: float = 1,
    time: Number = 1,
    stun: Number = 1,
    stun_anim: bool = False,
    ignore_wakeup: bool = True,
    damage: Number = 1,
    debree: int = 0,
    attack_type: AttackType = "Melee",
    blockable: bool = True,
    blockable_360: bool = False,
    cancel_enemy: bool = True,
    clear_knockback: bool = False,
    can_kill: bool = True,
    hit_ragdoll: bool = False,
    hit_user: bool = False,
    aim_last_hit: float = -1,
    continue_: bool = False,
    branch: str = "nil",
    branch_target: str = "nil",
    branch_collided: str = "nil",
    filter_interval: int = 1,
    reflect_count: int = 0,
    cache: bool = True,
):
    """Create a projectile.

    :param projectile_tag: The name of the tag. Used by VISUAL, HITBOX and SOUND nodes as a link to the projectile.
    :param cancel_projectile: Removes all projectiles with the same PROJECTILE TAG, if CACHE is enabled it won't remove the cached projectile.
    :param id_check: Makes the projectile tag only work in this move, if disabled all projectiles spawned with the same tag will be seen.
    :param spwan_at_projectile_tag: Spawns the projectile relative to an already existing projectile with this tag.
    :param position: The projectile's starting position, the origin being the player's center. (X, Y, Z)
    :param rotation: The projectile's rotation, relative to the player's rotation. (X, Y, Z)
    :param size: The size of the projectile. (X, Y, Z)
    :param speed: How fast the projectile should travel, in studs per second.
    :param time: How long the projectile should be active for.
    :param stun: How long the stun on hit should last for, in seconds.
    :param stun_anim: Plays a generic stun animation on the hit target.
    :param ignore_wakeup: Ignore the wakeup stun immunity (disable for accurate M1s).
    :param damage: How much damage should be dealt on hit.
    :param debree: If not 0, causes destruction. The value determines the Debree Fidelity, which is 2 by default. Negative values don't spawn debree.
    :param attack_type: The attack type of the projectile.
    :param blockable: The projectile is blockable from the front.
    :param blockable_360: The projectile is blockable regardless of orientation.
    :param cancel_enemy: Cancel the hit target(s).
    :param clear_knockback: Clears hit target(s) velocity, also cancelling their ragdoll.
    :param can_kill: The hitbox can kill the hit target(s). If disabled, the target(s) cannot receive more damage than their current health..
    :param hit_ragdoll: The hitbox can hit ragdolls.
    :param hit_user: The hitbox can hit the user of the skill.
    :param aim_last_hit: The projectile's rotation gets aligned towards the position of the LAST HIT target. (LAST HIT: target hit in the last (value) seconds.)
    :param continue_: The projectile continues travelling after hitting a target, or colliding with the environment.
    :param branch: Proceed to a BRANCH on hit.
    :param branch_target: Force the hit target(s) to proceed to a BRANCH.
    :param branch_collided: Proceed to a BRANCH if the projectile collided with the environment. If empty, the projectile ignores collisions
    :param filter_interval: The projectile, upon hitting a target, waits (value) seconds before it can hit the same target.
    :param reflect_count: How many times the projectile can bounce off the environment before despawning.
    :param cache: Stores projectile in the cache on hit, making PROJECTILE tag usable even after it's gone.
    """
    return {
        "K_NAME": "PROJECTILE",
        "DAMAGE": damage,
        "STUN": stun,
        "SPEED": speed,
        "ID CHECK": id_check,
        "CANCEL PROJECTILE": cancel_projectile,
        "SPAWN AT PROJECTILE TAG": spawn_at_projectile_tag,
        "SIZE": f"{size[0]}, {size[1]}, {size[2]}",
        "POSITION": f"{position[0]}, {position[1]}, {position[2]}",
        "ROTATION": f"{rotation[0]}, {rotation[1]}, {rotation[2]}",
        "ATTACK TYPE": attack_type,
        "PROJECTILE TAG": projectile_tag,
        "REFLECT COUNT": reflect_count,
        "FILTER INTERVAL": filter_interval,
        "BRANCH": branch,
        "BRANCH TARGET": branch_target,
        "BRANCH COLLIDED": branch_collided,
        "CONTINUE": continue_,
        "HIT RAGDOLL": hit_ragdoll,
        "STUN ANIM": stun_anim,
        "HIT USER": hit_user,
        "BLOCKABLE": blockable,
        "360 BLOCK": blockable_360,
        "CAN KILL": can_kill,
        "AIM LAST HIT": aim_last_hit,
        "TIME": time,
        "IGNORE WAKEUP": ignore_wakeup,
        "DEBREE": debree,
        "CANCEL ENEMY": cancel_enemy,
        "CACHE": cache,
        "CLEAR KNOCKBACK": clear_knockback,
    }


def COUNTER(
    attack_type: Sequence[AttackType] = ["Melee"],
    time: Number = 1,
    stun: Number = 1,
    cancel_enemy: bool = True,
    branch: str = "nil",
    branch_target: str = "nil",
    remove_on_hit: bool = True,
    reflect: bool = False,
    continue_: bool = False,
):
    """Start a counter.

    :param attack_type: The attack types to counter.
    :param time: How long the counter is active for, in seconds.
    :param stun: How long the counter should stun the countered target for, in seconds.
    :param cancel_enemy: Cancels the countered target.
    :param branch: Proceed to a BRANCH upon successfully countering a target.
    :param branch_target: Force the countered target to proceed to a BRANCH.
    :param remove_on_hit: The counter gets removed upon activating.
    :param reflect: Redirects all near projectiles.
    :param continue_: Removes the immunity for counters, meaning you will take damage when hit but the counter will still activate.
    """
    return {
        "K_NAME": "COUNTER",
        "TIME": time,
        "STUN": stun,
        "ATTACK TYPE2": ",".join(attack_type),
        "BRANCH": branch,
        "BRANCH TARGET": branch_target,
        "CANCEL ENEMY": cancel_enemy,
        "REMOVE ON HIT": remove_on_hit,
        "REFLECT": reflect,
        "CONTINUE": continue_,
    }


def TAG(
    tag: str = "nil",
    value: str = "nil",
    time: Number = 1,
    check: bool = False,
    add_remove: bool = True,
    set_value: bool = True,
    branch: str = "nil",
    last_hit: float = -1,
):
    """Create a tag.

    :param tag: The name of the tag. This name can be used as a variable by all TAG nodes.
    :param value: Value of the tag. Can be a number, or a string of text.
    :param time: How long the tag should be active for, if changed.
    :param check: Checks if the tag's value matches (value). Performing *less than* and *greater than* operations can be done by prefixing the value with < or > (e.g. <1 for *less than 1*).
    :param add_remove: Only applicable if Set[_value] is false. If true, adds +(value) to the tag's value. If false, subtracts.
    :param set_value: Replaces the tag's value with (value)
    :param branch: Only applicable if Check is true. The branch that shall be proceeded to if Check successfully completes the comparison operation (e.g. if the tag's value is equal to (value), then proceed to BRANCH.)
    :param last_hit: Activates this NODE on a target hit in the last X seconds.
    """
    return {
        "K_NAME": "TAG",
        "TAG": tag,
        "VALUE": value,
        "TIME": time,
        "ADD/REMOVE": add_remove,
        "CHECK": check,
        "SET": set_value,
        "BRANCH": branch,
        "LAST HIT": last_hit,
    }


def STATE(
    state: States = "",
    value: float = 1,
    time: Number = 1,
    cancel_on_end: bool = False,
    disable_burst: bool = False,
    last_hit: float = -1,
    check: bool = False,
    branch: str = "nil",
    state_tag: str = "nil",
):
    """Check or set a character state.

    :param state: The state to check or set.
    :param value: Used for SpeedMultiplier, JumpMultiplier, and Scale.
    :param time: How long the State should be active for.
    :param cancel_on_end: The state gets cancelled when the skill ends.
    :param disable_burst: Burst is disabled while the State is active.
    :param last_hit: Activates this NODE on a target hit in the last X seconds.
    :param check: Checks if LAST HIT has that state
    :param branch: Only applicable if Check is true. The BRANCH that shall be proceeded to if Check successfully completes the state check, then proceed to BRANCH.
    :param state_tag: The name of the tag. Used by other STATE nodes to Cancel the state, if the selected State is "Cancel"
    """
    return {
        "K_NAME": "STATE",
        "STATE": state,
        "VALUE": value,
        "TIME": time,
        "CANCEL ON END": cancel_on_end,
        "DISABLE BURST": disable_burst,
        "LAST HIT": last_hit,
        "CHECK": check,
        "BRANCH": branch,
        "STATE TAG": state_tag,
    }


def TELEPORT(
    position: tuple[float, float, float] = (0, 0, 0),
    rotation: tuple[float, float, float] = (0, 0, 0),
    last_hit: float = -1,
    projectile_tag: str = "nil",
    relative_from_branch: bool = False,
    ignore_walls: bool = True,
    relative_rotation: bool = False,
):
    """Teleport to an offset.

    :param position: Character's offset from last hit. (X, Y, Z)
    :param rotation: Character's rotation at the location. (X, Y, Z)
    :param last_hit: Applies POSITION and ROTATION of the LAST HIT target
    :param projectile_tag: Prioritizes the projectile with this tag instead of the LAST HIT target.
    :param relative_from_branch: Prioritizes the origin of branch instead of the LAST HIT target
    :param ignore_walls: Teleport ignores any obstacles on its way.
    :param relative_rotation: Aligns the offsets relative to your own orientation
    """
    return {
        "K_NAME": "TELEPORT",
        "POSITION": f"{position[0]}, {position[1]}, {position[2]}",
        "ROTATION": f"{rotation[0]}, {rotation[1]}, {rotation[2]}",
        "PROJECTILE TAG": projectile_tag,
        "LAST HIT": last_hit,
        "RELATIVE FROM BRANCH": relative_from_branch,
        "IGNORE WALLS": ignore_walls,
        "RELATIVE ROTATION": relative_rotation,
    }


def PARTICLE_EMITTER(
    projectile_tag: str = "nil",
    last_hit: float = -1,
    part_size: Sequence[float] = (0, 0, 0),
    texture: int = 0,
    emit_count: float = 10,
    rate: float = 0,
    duration: Number = 0,
    color: str = "255,255,255 0,0,0",
    size: Sequence[float] = (1, 0),
    brightness: float = 1,
    transparency: Sequence[float] = (0, 1),
    squash: Sequence[float] = (0, 0),
    lifetime: Sequence[float] = (0.5, 1),
    speed: Sequence[float] = (5, 5),
    rotation: Sequence[float] = (0, 0),
    rot_speed: Sequence[float] = (0, 0),
    acceleration: Sequence[float] = (0, 0, 0),
    drag: float = 0,
    light_emission: float = 0,
    light_influence: float = 1,
    zoffset: float = 0,
    spread_angle: Sequence[float] = (0, 0, 0),
    position: Sequence[float] = (0, 0, 0),
    lock_to_part: bool = False,
    limb: BodyParts = "HumanoidRootPart",
    orientation_type: ParticleOrientations = "FacingCamera",
    emission_direction: EmissionDirection = "Top",
    flipbook_size: Sequence[float] = (0, 0),
    flipbook_mode: ParticleFlipbookModes = "OneShot",
    flipbook_framerate: Sequence[float] = (10, 10),
    emitter_shape: ParticleShapes = "Box",
    emitter_shape_inout: str = "Inward",
    shape_partial: float = 0,
    run_on_server: bool = False,
    client_sided: bool = False,
    cancel_tag: str = "nil",
    cancel: bool = False,
    cancel_on_interrupt: bool = False,
):
    """Emit particles.

    :param projectile_tag: The name of a projectile's tag. I matched with an existing projectile, the effect's origin (i.e. "Limb") is set to the projectile's position.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    :param part_size: Keep at 0, 0, 0 to use attachments, otherwisemakes a part with that size and spawns particles inside of it. (X, Y, Z)
    :param texture: The effect's texture. Determined by an AssetID.
    :param emit_count: Amount of particles to spawn at once. (DURATION MUST BE SET TO 0)
    :param rate: Particles per second. Only active if DURATION is > 0.
    :param duration: Seconds the emitter stays enabled. 0 = EMIT COUNT.
    :param color: ColorSequence, colors seperated by spaces. (r,g,b r,g,b r,g,b)
    :param size: NumberSequence, values separated by commas (size1, size2, size3...)
    :param brightness: Particle brightness.
    :param transparency: NumberSequence, same as SIZE but for transparency.
    :param squash: NumberSequence, same as SIZE but for squash.
    :param lifetime: Particle lifetime in seconds. (min, max)
    :param speed: Particle speed. (min, max)
    :param rotation: Starting rotation of texture (min, max)
    :param rot_speed: Rotation speed (min, max)
    :param acceleration: Acceleration of particle in world space. (X, Y, Z)
    :param drag: Particle slowdown over time.
    :param light_emission: How much the particles glows (0-1).
    :param light_influence: How much lighting affects the particle (0-1).
    :param zoffset: Depth offset from the camera.
    :param spread_angle: Particle direction spread (X, Y, Z)
    :param position: The effect's offset from the selected Limb. (X, Y, Z)
    :param lock_to_part: Particles move with the selected limb instead of staying in the same place.
    :param limb: The body part to use as the emitter's center.
    :param orientation_type: How the particles face.
    :param emission_direction: The direction particles emit from.
    :param flipbook_size: The spritesheet split size. (X, Y)
    :param flipbook_mode: How the flipbook plays.
    :param flipbook_framerate: The flipbook frame rate. (Min, Max)
    :param emitter_shape: The emitter's shape.
    :param emitter_shape_inout: The direction particles emit from the shape.
    :param shape_partial: No idea what this means.
    :param run_on_server: Runs the effect on server and for newly joined players as well (use for permanent auras, might cause performance issues on overuse)
    :param client_sided: Runs the effect only for the target's client. (does not work with RUN ON SERVER)
    :param cancel_tag: The tag used to cancel this emitter.
    :param cancel: Cancel all emitters with same tag.
    :param cancel_on_interrupt: Cancel all emitters with same tag on interruption.
    """
    return {
        "K_NAME": "PARTICLE",
        "PROJECTILE TAG": projectile_tag,
        "LAST HIT": last_hit,
        "PART SIZE": _format_sequence(part_size),
        "TEXTURE": texture,
        "EMIT COUNT": emit_count,
        "RATE": rate,
        "DURATION": duration,
        "COLOR": color,
        "SIZE": _format_sequence(size),
        "BRIGHTNESS": brightness,
        "TRANSPARENCY": _format_sequence(transparency),
        "SQUASH": _format_sequence(squash),
        "LIFETIME": _format_sequence(lifetime),
        "SPEED": _format_sequence(speed),
        "ROTATION": _format_sequence(rotation),
        "ROT SPEED": _format_sequence(rot_speed),
        "ACCELERATION": _format_sequence(acceleration),
        "DRAG": drag,
        "LIGHT EMISSION": light_emission,
        "LIGHT INFLUENCE": light_influence,
        "ZOFFSET": zoffset,
        "SPREAD ANGLE": _format_sequence(spread_angle),
        "POSITION": _format_sequence(position),
        "LOCK TO PART": lock_to_part,
        "BODY PART": limb,
        "ORIENTATION TYPE": orientation_type,
        "EMISSION DIRECTION": emission_direction,
        "FLIPBOOK SIZE": _format_sequence(flipbook_size),
        "FLIPBOOK MODE": flipbook_mode,
        "FLIPBOOK FRAMERATE": _format_sequence(flipbook_framerate),
        "SHAPE": emitter_shape,
        "SHAPE INOUT": emitter_shape_inout,
        "SHAPE PARTIAL": shape_partial,
        "RUN ON SERVER": run_on_server,
        "CLIENT SIDED": client_sided,
        "CANCEL TAG": cancel_tag,
        "CANCEL": cancel,
        "CANCEL ON INTERRUPT": cancel_on_interrupt,
    }


def NPC(
    ai: AIBehavior = "None",
    npc_id: str = "nil",
    base_character: BaseCharacter = "HONORED ONE",
    character: "Character | None" = None,
    position: Sequence[float] = (0, 0, 4),
    rotation: Sequence[float] = (0, 0, 0),
    speed: Number = 1,
    jump: Number = 1,
    health: Number = 100,
    shirt: int = 0,
    pants: int = 0,
    branch: str = "nil",
    time: Number = -1,
    projectile_tag: str = "nil",
    inherit_team: bool = False,
    targets_ally: bool = False,
    targets_npcs: bool = False,
    targets_players: bool = True,
    friendly_fire: bool = True,
    range: Number = 100,
    invisible: bool = False,
    despawn_without_target: bool = True,
    despawn_without_user: bool = True,
    die_when_despawn: bool = True,
):
    """Spawn an NPC.

    :param ai: The NPC's AI behavior.
    :param npc_id: An identifier for the NPC for the NPC Command node.
    :param base_character: The base character to inherit moves from.
    :param character: The character moveset to give the NPC.
    :param position: The NPC's position, the origin being the player's center. (X, Y, Z)
    :param rotation: The NPC's rotation, relative to the player's orientation. (X, Y, Z)
    :param speed: Change how fast the NPC walks.
    :param jump: Change how high the NPC jumps.
    :param health: Change how much health the NPC starts with.
    :param shirt: The AssetID assigned to the NPC's shirt.
    :param pants: The AssetID assigned to the NPC's pants.
    :param branch: Proceed to a branch.
    :param time: How long to keep the NPC alive, set to -1 to disable.
    :param projectile_tag: Summons the NPC relative to a projectile.
    :param inherit_team: Does the NPC carry over your current team?
    :param targets_ally: Does the NPC attempt to attack allies?
    :param targets_npcs: Does the NPC attempt to attack other NPCs?
    :param targets_players: Does the NPC attempt to attack other players?
    :param friendly_fire: Can it be hit by its own allies?
    :param range: The max range it searches for targets.
    :param invisible: Spawn an invisible NPC.
    :param despawn_without_target: Despawns the NPC when there isn't a target in range.
    :param despawn_without_user: Despawns the NPC when the user isn't around.
    :param die_when_despawn: Kills the NPC when despawning instead of deleting it.
    """
    return {
        "K_NAME": "NPC",
        "SPEED": speed,
        "TARGETS ALLY": targets_ally,
        "DESPAWN WITHOUT USER": despawn_without_user,
        "DESPAWN WITHOUT TARGET": despawn_without_target,
        "AI": ai,
        "INHERIT TEAM": inherit_team,
        "BRANCH": branch,
        "CHARACTER": base_character,
        "CHARACTER CODE": character.export_character_code() if character else "",
        "TARGETS NPCS": targets_npcs,
        "POSITION": _format_sequence(position),
        "FRIENDLY FIRE": friendly_fire,
        "TIME": time,
        "PANTS": pants,
        "INVISIBLE": invisible,
        "SHIRT": shirt,
        "TARGETS PLAYERS": targets_players,
        "RANGE": range,
        "HEALTH": health,
        "NPC ID": npc_id,
        "ROTATION": _format_sequence(rotation),
        "PROJECTILE TAG": projectile_tag,
        "DIE WHEN DESPAWN": die_when_despawn,
        "JUMP": jump,
    }


def NPC_COMMAND(
    npc_id: str = "nil",
    npc_action: NPCAction = "Follow Me",
    last_hit: float = -1,
    key: int = -1,
    branch: str = "nil",
):
    """Send a command to NPCs.

    :param npc_id: The NPC identifier to look for.
    :param npc_action: The command to execute.
    :param last_hit: Changes the target to lsat hit. Set to -1 to target mouse and 0 to revert.
    :param key: The move to use. (-1 for random move)
    :param branch: The branch to use.
    """
    return {
        "NPC ID": npc_id,
        "K_NAME": "NPCCMD",
        "KEY": key,
        "NPC ACTION": npc_action,
        "LAST HIT": last_hit,
        "BRANCH": branch,
    }


def ADD_AWAKENING(amount: float = 5):
    """Add to your awakening bar.

    :param amount: The amount to add to the target's awakening bar.
    """
    return {"K_NAME": "ULTGIB", "AMOUNT": amount}


def ADD_HEALTH(amount: float = 5):
    """Add to your health bar.

    :param amount: The amount to add to the target's health bar.
    """
    return {"K_NAME": "HPGIB", "AMOUNT": amount}


def ADD_EVASION(amount: float = 5):
    """Add to your evasion bar.

    :param amount: The amount to add to the target's evasion bar.
    """
    return {"K_NAME": "EVGIB", "AMOUNT": amount}


def HIT_CANCEL(
    time: float | Literal["inf"] = 1,
    flip: bool = False,
    endlag: float = 1,
    branch: str = "nil",
):
    """Cancel the skill.

    :param time: Proceeds to BRANCH depending on the value of Flip.
    :param flip: If set to FALSE: proceed to branch if a target WAS hit in the last (Time) seconds. If set to TRUE: proceed to branch if a target WASN'T hit in the last (Time) seconds.
    :param endlag: Become stunned for (value) seconds on cancel.
    :param branch: The BRANCH the user shall proceed to.
    """
    return {
        "K_NAME": "HITCNCL",
        "TIME": time,
        "ENDLAG": endlag,
        "BRANCH": branch,
        "FLIP": flip,
    }


def SET_COOLDOWN(key: int = -1, cooldown: float = -1):
    """Set the cooldown of a skill.

    :param key: The move to set cooldown for. (-1 for current move)
    :param cooldown: The cooldown itself. (-1 for default cooldown)
    """
    return {"KEY": key, "K_NAME": "SETCD", "COOLDOWN": cooldown}


def LOOP(
    loop_back: int = 1, loop_amount: int = 3, hold: bool = False, shared: bool = False
):
    """Loop the current skill.

    :param loop_back: The number of nodes behind the LOOP node to loop.
    :param loop_amount: The number of times to loop.
    :param hold: Hold the skill state active.
    :param shared: Stores the amount of times it loops instead of resetting and shares it with other branches.
    """
    return {
        "LOOP BACK": loop_back,
        "HOLD": hold,
        "LOOP AMOUNT": loop_amount,
        "SHARED": shared,
        "K_NAME": "LOOP",
    }


def LOOK(
    time: float = 1,
    smoothness: float = 40,
    horizontal_only: bool = False,
    last_hit: float = -1,
    relative_from_branch: bool = False,
    projectile_tag: str = "nil",
    camera_direction: bool = False,
    grounded: bool = False,
):
    """Rotate the player to look at something.

    :param time: How long it should be active for.
    :param smoothness: How fast should the constraint snap. (10 <-> 200)
    :param horizontal_only: Unlocks verticality on the constraint.
    :param last_hit: Target to look at, -1 to look at the cursor.
    :param relative_from_branch: Prioritizes the origin of branch instead of the LAST HIT target.
    :param camera_direction: Looks at the camera's direction instead of the LAST HIT target.
    :param grounded: Vertical direction affects character's vertical position.
    """
    return {
        "K_NAME": "LOOK",
        "TIME": time,
        "SMOOTHNESS": smoothness,
        "HORIZONTAL ONLY": horizontal_only,
        "LAST HIT": last_hit,
        "RELATIVE FROM BRANCH": relative_from_branch,
        "PROJECTILE TAG": projectile_tag,
        "CAMERA DIRECTION": camera_direction,
        "GROUNDED": grounded,
    }


def SET_MELEE(combo: int = 0, offset: float = 0, last_hit: float = -1):
    """Set the target's current melee combo.

    :param combo: What part of the melee combo you are set to. Set this to -1 to keep last used melee combo.
    :param offset: How long before the melee resets back to 0.
    :param last_hit: Activates this NODE on a target hit in the last (value) seconds.
    """
    return {
        "K_NAME": "SETMELEE",
        "COMBO": combo,
        "OFFSET": offset,
        "LAST HIT": last_hit,
    }
