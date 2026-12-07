import os
import random

import ui
from monsters_data import create_monsters


SPECIAL_CHANCE = 0.20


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


def main():
    if os.name == "nt":
        os.system("")

    monsters = create_monsters()
    player = ui.choose_monster(monsters)
    cpu = random.choice([monster for monster in monsters if monster is not player])
    ui.show_matchup(player, cpu)

    while player.hp > 0 and cpu.hp > 0:
        ui.show_battle_hp(player, cpu)
        player_action = ui.choose_action()
        cpu_action = random.choices(("1", "2"), weights=(3, 1))[0]

        # 防御は攻撃より先に適用し、ターンが終わると解除する。
        player_multiplier = guard(player) if player_action == "2" else 1
        cpu_multiplier = guard(cpu) if cpu_action == "2" else 1
        if player_action == "1":
            attack(player, cpu, cpu_multiplier)
        if cpu_action == "1" and cpu.hp > 0:
            attack(cpu, player, player_multiplier)
        ui.pause_after_turn()

    ui.show_result(player, cpu)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        ui.show_exit()
