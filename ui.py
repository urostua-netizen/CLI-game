import time


HP_BAR_WIDTH = 20
WAIT_TIME = 0.5
TURN_WAIT_TIME = 0.3


def choose_monster(monsters):
    print("=== モンスターバトル ===")
    for number, monster in enumerate(monsters, start=1):
        print(
            f"{number}. {monster.name} "
            f"（HP {monster.hp} / 攻撃 {monster.attack} / 防御 {monster.defense}）"
        )

    choices = {str(number): monster for number, monster in enumerate(monsters, start=1)}
    valid_range = f"1〜{len(choices)}"
    while True:
        choice = input(f"モンスターを選んでください（{valid_range}）> ").strip()
        if choice in choices:
            return choices[choice]
        print(f"{valid_range}の数字を入力してください。")


def show_hp(monster, label):
    filled = (monster.hp * HP_BAR_WIDTH + monster.max_hp - 1) // monster.max_hp
    remaining = "#" * filled
    if remaining:
        remaining = f"\033[32m{remaining}\033[0m"
    bar = remaining + "-" * (HP_BAR_WIDTH - filled)
    print(f"{label} {monster.name} [{bar}] {monster.hp}/{monster.max_hp} HP")


def choose_action(monster):
    skills = {str(number): skill for number, skill in enumerate(monster.skills, start=3)}
    print("[1] 攻撃  [2] 防御")
    for number, skill in skills.items():
        print(f"[{number}] {skill.name} (残{skill.uses}/{skill.max_uses})  {skill.description}")
    while True:
        choice = input("行動を選んでください > ").strip()
        if choice in ("1", "2"):
            return choice
        skill = skills.get(choice)
        if skill is None:
            print("表示された番号を入力してください。")
        elif skill.uses == 0:
            print(f"{skill.name}の使用回数が残っていません。")
        else:
            return skill


def show_matchup(player, cpu):
    print(f"\n{player.name}（あなた） vs {cpu.name}（CPU）")
    for label, monster in (("あなた", player), ("CPU", cpu)):
        print(f"\n{label} {monster.name}")
        print(monster.art)


def show_battle_hp(player, cpu):
    print()
    show_hp(player, "あなた")
    show_hp(cpu, "CPU")


def show_guard(monster, hardened):
    if hardened:
        print(f"{monster.name}は硬化防御！ このターンの被ダメージを0にする。")
    else:
        print(f"{monster.name}は防御！ このターンの被ダメージを半分にする。")


def announce_attack(attacker):
    print(f"{attacker.name}の攻撃！", flush=True)
    time.sleep(WAIT_TIME)


def announce_skill(user, skill):
    print(f"{user.name}の{skill.name}！ {skill.description}", flush=True)
    time.sleep(WAIT_TIME)


def show_heal(monster, amount):
    print(f"{monster.name}のHPが{amount}回復。残りHP {monster.hp}")


def show_hit(attacker, defender, damage, critical):
    if critical:
        print(f"{attacker.name}のクリティカル！")
    print(f"{defender.name}に{damage}ダメージ。残りHP {defender.hp}")


def pause_after_turn():
    time.sleep(TURN_WAIT_TIME)


def show_result(player, cpu):
    show_battle_hp(player, cpu)
    print("\nあなたの勝ち！" if player.hp > 0 else "\nCPUの勝ち！")


def show_exit():
    print("\nゲームを終了しました。")
