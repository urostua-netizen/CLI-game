from dataclasses import replace

import ui
from models import Skill


_SIGNATURE_SKILLS = {
    "リザードマン": Skill("二連斬り", "攻撃力70%で2回攻撃。", "double_hit", 70, 2),
    "ドラゴン": Skill("灼熱ブレス", "攻撃力150%で攻撃。", "strike", 150, 1),
    "ゴーレム": Skill("岩砕き", "攻撃力に自分の防御力を足して攻撃。", "armor_strike", 100, 2),
    "フェニックス": Skill("灰からの再生", "自分のHPを12回復。", "heal", 12, 1),
    "スライム": Skill("分裂", "このターンの被ダメージを半減し、ターン終了時にHPを6回復。", "split", 6, 1),
    "ミミック": Skill("かみつき罠", "直前の防御でダメージを受けていれば威力+3。", "trap", 3, 2),
    "ワイバーン": Skill("急降下", "相手の防御力を半分として攻撃。", "half_armor", 100, 1),
}

_GENERAL_SKILLS = (
    Skill("応急手当", "自分のHPを8回復。", "heal", 8, 1),
    Skill("貫通突き", "相手の防御力を3低く見て攻撃。", "pierce", 3, 2),
    Skill("追い打ち", "攻撃力80%と40%で連続攻撃。", "follow_up", 80, 2),
)


def create_signature_skill(monster_name):
    return replace(_SIGNATURE_SKILLS[monster_name])


def create_general_skills():
    return [replace(skill) for skill in _GENERAL_SKILLS]


def heal(user, amount):
    before = user.hp
    user.hp = min(user.max_hp, user.hp + amount)
    ui.show_heal(user, user.hp - before)


def execute_skill(user, target, skill, target_multiplier, *, blocked_damage_last_turn=False):
    if skill.uses <= 0:
        raise ValueError(f"{skill.name}の使用回数が残っていません。")

    skill.uses -= 1
    ui.announce_skill(user, skill)
    if skill.skill_type == "heal":
        heal(user, skill.power)
        return
    if skill.skill_type == "split":
        # 先に防御を宣言し、回復は両者の行動後に処理する。
        return

    defense = target.defense
    hit_powers = (user.attack,)
    match skill.skill_type:
        case "double_hit":
            hit_powers = (user.attack * skill.power // 100,) * 2
        case "strike":
            hit_powers = (user.attack * skill.power // 100,)
        case "armor_strike":
            hit_powers = (user.attack + user.defense,)
        case "trap":
            bonus = skill.power if blocked_damage_last_turn else 0
            hit_powers = (user.attack + bonus,)
        case "half_armor":
            defense //= 2
        case "pierce":
            defense = max(0, defense - skill.power)
        case "follow_up":
            hit_powers = (user.attack * skill.power // 100, user.attack * 40 // 100)
        case _:
            raise ValueError(f"未定義の技タイプ: {skill.skill_type}")

    for power in hit_powers:
        damage = int(max(1, power - defense) * target_multiplier)
        target.hp = max(0, target.hp - damage)
        ui.show_hit(user, target, damage, critical=False)
        if target.hp == 0:
            break


def finish_skill(user, action):
    if isinstance(action, Skill) and action.skill_type == "split" and user.hp > 0:
        heal(user, action.power)
