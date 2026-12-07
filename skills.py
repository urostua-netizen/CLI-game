from dataclasses import replace

import ui
from models import Skill


_SIGNATURE_SKILLS = {
    "リザードマン": Skill("二連斬り", "攻撃力{power}%で2回攻撃。", "double_hit", 70, 2),
    "ドラゴン": Skill("灼熱ブレス", "攻撃力{power}%で攻撃。", "strike", 150, 1),
    "ゴーレム": Skill("岩砕き", "攻撃力に自分の防御力を足して攻撃。", "armor_strike", 100, 2),
    "フェニックス": Skill("灰からの再生", "自分のHPを{power}回復。", "heal", 12, 1),
    "スライム": Skill("分裂", "このターンの被ダメージを半減し、ターン終了時にHPを{power}回復。", "split", 6, 1),
    "ミミック": Skill("かみつき罠", "反撃の構え中に使うと、反撃ボーナスに加えてダメージ+{power}。", "trap", 3, 2),
    "ワイバーン": Skill("急降下", "相手の防御力を半分として攻撃。", "half_armor", 100, 1),
}

_GENERAL_SKILLS = (
    Skill("応急手当", "自分のHPを{power}回復。", "heal", 8, 1),
    Skill("貫通突き", "相手の防御力を{power}低く見て攻撃。", "pierce", 3, 2),
    Skill("追い打ち", "攻撃力{power}%と40%で連続攻撃。", "follow_up", 80, 2),
)


def create_signature_skill(monster_name):
    return replace(_SIGNATURE_SKILLS[monster_name])


def create_general_skills():
    return [replace(skill) for skill in _GENERAL_SKILLS]


def upgrade_skill(skill):
    skill.level += 1
    if skill.level % 2 == 1 or skill.skill_type in ("armor_strike", "half_armor"):
        skill.max_uses += 1
        change = f"最大使用回数 +1（{skill.max_uses}回）"
    else:
        increase = 10 if skill.skill_type in ("double_hit", "strike", "follow_up") else 2
        skill.power += increase
        change = f"効果量 +{increase}（{skill.power}）"
    return f"{skill.name} が Lv.{skill.level} に強化された！ {change}"


def heal(user, amount):
    before = user.hp
    user.hp = min(user.max_hp, user.hp + amount)
    ui.show_heal(user, user.hp - before)


def is_attack_skill(action):
    return isinstance(action, Skill) and action.skill_type not in ("heal", "split")


def execute_skill(user, target, skill, target_multiplier, *, counter_bonus=0):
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
    extra_damage = counter_bonus
    hit_powers = (user.attack,)
    match skill.skill_type:
        case "double_hit":
            hit_powers = (user.attack * skill.power // 100,) * 2
        case "strike":
            hit_powers = (user.attack * skill.power // 100,)
        case "armor_strike":
            hit_powers = (user.attack + user.defense,)
        case "trap":
            if counter_bonus:
                extra_damage += skill.power
        case "half_armor":
            defense //= 2
        case "pierce":
            defense = max(0, defense - skill.power)
        case "follow_up":
            hit_powers = (user.attack * skill.power // 100, user.attack * 40 // 100)
        case _:
            raise ValueError(f"未定義の技タイプ: {skill.skill_type}")

    # 連撃でも、反撃の加算は攻撃1回につき一度だけ。
    for index, power in enumerate(hit_powers):
        bonus = extra_damage if index == 0 else 0
        damage = int((max(1, power - defense) + bonus) * target_multiplier)
        target.hp = max(0, target.hp - damage)
        ui.show_hit(user, target, damage, critical=False)
        if target.hp == 0:
            break


def finish_skill(user, action):
    if isinstance(action, Skill) and action.skill_type == "split" and user.hp > 0:
        heal(user, action.power)
