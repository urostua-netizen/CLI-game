import os
import random

import ui
from models import Skill
from monsters_data import create_monsters
from skills import execute_skill, finish_skill


SPECIAL_CHANCE = 0.20
CPU_SKILL_CHANCE = 0.25


def guard(monster):
    hardened = random.random() < SPECIAL_CHANCE
    ui.show_guard(monster, hardened)
    return 0 if hardened else 0.5


def attack(attacker, defender, damage_multiplier):
    ui.announce_attack(attacker)
    damage = max(1, attacker.attack - defender.defense + random.randint(-2, 2))
    critical = random.random() < SPECIAL_CHANCE
    if critical:
        damage *= 2
    damage = int(damage * damage_multiplier)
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


def take_action(user, target, action, target_multiplier, blocked_damage_last_turn):
    if action == "1":
        attack(user, target, target_multiplier)
    elif isinstance(action, Skill) and action.skill_type != "split":
        execute_skill(
            user, target, action, target_multiplier,
            blocked_damage_last_turn=blocked_damage_last_turn,
        )


def battle(player, cpu):
    player.reset_skills()
    cpu.reset_skills()
    ui.show_matchup(player, cpu)
    player_blocked_damage = cpu_blocked_damage = False

    while player.hp > 0 and cpu.hp > 0:
        ui.show_battle_hp(player, cpu)
        player_action = ui.choose_action(player)
        cpu_action = choose_cpu_action(cpu)
        player_hp, cpu_hp = player.hp, cpu.hp

        # 両者の防御を先に有効にしてから、プレイヤーとCPUの順で行動する。
        player_multiplier = prepare_defense(player, cpu, player_action)
        cpu_multiplier = prepare_defense(cpu, player, cpu_action)
        take_action(player, cpu, player_action, cpu_multiplier, player_blocked_damage)
        if cpu.hp > 0:
            take_action(cpu, player, cpu_action, player_multiplier, cpu_blocked_damage)

        player_blocked_damage = player_action == "2" and player.hp < player_hp
        cpu_blocked_damage = cpu_action == "2" and cpu.hp < cpu_hp
        finish_skill(player, player_action)
        finish_skill(cpu, cpu_action)
        ui.pause_after_turn()

    ui.show_result(player, cpu)


def main():
    if os.name == "nt":
        os.system("")

    monsters = create_monsters()
    player = ui.choose_monster(monsters)
    cpu = random.choice([monster for monster in monsters if monster is not player])
    battle(player, cpu)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        ui.show_exit()
