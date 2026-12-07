import os
import random
from copy import deepcopy

import ui
from models import Skill
from monsters_data import create_monsters
from skills import (
    create_general_skills,
    execute_skill,
    finish_skill,
    heal,
    is_attack_skill,
    upgrade_skill,
)


SPECIAL_CHANCE = 0.20
CPU_SKILL_CHANCE = 0.25
COUNTER_BONUS = 5
VICTORY_EXP = 75
MAX_NEXT_EXP = 150


def guard(monster):
    hardened = random.random() < SPECIAL_CHANCE
    ui.show_guard(monster, hardened)
    return 0 if hardened else 0.5


def attack(attacker, defender, damage_multiplier, counter_bonus=0):
    ui.announce_attack(attacker)
    damage = max(1, attacker.attack - defender.defense + random.randint(-2, 2))
    critical = random.random() < SPECIAL_CHANCE
    if critical:
        damage *= 2
    damage = int((damage + counter_bonus) * damage_multiplier)
    defender.hp = max(0, defender.hp - damage)
    ui.show_hit(attacker, defender, damage, critical)


def choose_cpu_action(cpu):
    available = [skill for skill in cpu.skills if skill.uses > 0]
    if available and random.random() < CPU_SKILL_CHANCE:
        return random.choice(available)
    return random.choices(("1", "2"), weights=(3, 1))[0]


def prepare_defense(user, target, action):
    if action == "2":
        return guard(user)
    if isinstance(action, Skill) and action.skill_type == "split":
        execute_skill(user, target, action, 1)
        return 0.5
    return 1


def take_action(user, target, action, target_multiplier, counter_ready):
    counter_bonus = COUNTER_BONUS if counter_ready else 0
    if action == "1":
        attack(user, target, target_multiplier, counter_bonus)
    elif isinstance(action, Skill) and action.skill_type != "split":
        execute_skill(
            user, target, action, target_multiplier,
            counter_bonus=counter_bonus,
        )


def is_attack_action(action):
    return action == "1" or is_attack_skill(action)


def battle(player, cpu, stage):
    ui.show_matchup(player, cpu, stage)
    player_counter_ready = cpu_counter_ready = False

    while player.hp > 0 and cpu.hp > 0:
        ui.show_battle_hp(player, cpu, stage)
        cpu_action = choose_cpu_action(cpu)
        if is_attack_skill(cpu_action):
            ui.show_attack_warning(cpu, cpu_action)
        player_action = ui.choose_action(player)

        # 両者の防御を先に有効にしてから、プレイヤーとCPUの順で行動する。
        player_multiplier = prepare_defense(player, cpu, player_action)
        cpu_multiplier = prepare_defense(cpu, player, cpu_action)
        take_action(player, cpu, player_action, cpu_multiplier, player_counter_ready)
        if cpu.hp > 0:
            take_action(cpu, player, cpu_action, player_multiplier, cpu_counter_ready)

        # 攻撃を受けた防御だけが、次のターンの反撃を準備する。
        player_counter_ready = (
            player.hp > 0 and cpu.hp > 0 and player_action == "2" and is_attack_action(cpu_action)
        )
        cpu_counter_ready = cpu.hp > 0 and cpu_action == "2" and is_attack_action(player_action)
        if player_counter_ready:
            ui.show_counter_ready(player, COUNTER_BONUS)
        if cpu_counter_ready:
            ui.show_counter_ready(cpu, COUNTER_BONUS)
        finish_skill(player, player_action)
        finish_skill(cpu, cpu_action)
        ui.pause_after_turn()

    ui.show_result(player, cpu, stage)


def create_enemy(monsters, stage):
    enemy = deepcopy(random.choice(monsters))
    progression = max(0, stage - 2)
    enemy.level = 1 + progression // 2
    enemy.name = f"Lv.{enemy.level} {enemy.name}"
    if stage == 1:
        enemy.max_hp = max(1, enemy.max_hp * 85 // 100)
        enemy.attack = max(1, enemy.attack * 85 // 100)
        enemy.defense = max(1, enemy.defense * 85 // 100)
    else:
        enemy.max_hp += 3 * progression
        stat_bonus = 3 * (enemy.level - 1)
        enemy.attack += stat_bonus
        enemy.defense += stat_bonus
    enemy.hp = enemy.max_hp
    enemy.reset_skills()
    return enemy


def apply_level_up_reward(player):
    hp_reward = "体力増強＆回復（最大HP +8、最大HPの50%回復）"
    attack_reward = "攻撃強化（攻撃力 +2）"
    defense_reward = "防御強化（防御力 +2）"
    upgrade_reward = "技の強化（覚えている技から1つ選んで強化）"
    learn_reward = "新しい技の習得（未習得の汎用技をランダムで1つ）"
    known = {skill.name for skill in player.skills}
    unlearned = [skill for skill in create_general_skills() if skill.name not in known]
    options = [hp_reward, attack_reward, defense_reward]
    if player.skills:
        options.append(upgrade_reward)
    if unlearned:
        options.append(learn_reward)

    reward = ui.choose_level_up_reward(random.sample(options, 3))
    ui.show_reward(reward)
    if reward == hp_reward:
        player.max_hp += 8
        heal(player, player.max_hp // 2)
    elif reward == attack_reward:
        player.attack += 2
    elif reward == defense_reward:
        player.defense += 2
    elif reward == upgrade_reward:
        ui.show_reward(upgrade_skill(ui.choose_skill_to_upgrade(player)))
    elif reward == learn_reward:
        skill = random.choice(unlearned)
        player.skills.append(skill)
        ui.show_reward(f"{skill.name}を覚えた！")


def process_victory(player):
    player.exp += VICTORY_EXP
    ui.show_exp(player, VICTORY_EXP)
    while player.exp >= player.next_exp:
        player.exp -= player.next_exp
        player.level += 1
        player.max_hp += 8
        player.attack += 2
        player.defense += 2
        player.next_exp = min(MAX_NEXT_EXP, player.next_exp + 10)
        ui.show_level_up(player)
        ui.show_reward("最大HP +8、攻撃力 +2、防御力 +2")
        apply_level_up_reward(player)

    player.reset_skills()
    ui.show_reward("勝利ボーナス。技の使用回数が全回復し、HPが回復します。")
    heal(player, player.max_hp // 2)


def play_run(monsters):
    player = deepcopy(ui.choose_monster(monsters))
    wins = 0
    while player.hp > 0:
        stage = wins + 1
        cpu = create_enemy(monsters, stage)
        battle(player, cpu, stage)
        if player.hp == 0:
            break
        wins += 1
        process_victory(player)
        if not ui.choose_next_stage():
            break
    ui.show_run_result(player, wins)


def main():
    if os.name == "nt":
        os.system("")

    monsters = create_monsters()
    while True:
        play_run(monsters)
        if not ui.choose_retry():
            ui.show_exit()
            return


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        ui.show_exit()
