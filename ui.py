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
    while True:
        choice = input("モンスターを選んでください（1〜3）> ").strip()
        if choice in choices:
            return choices[choice]
        print("1〜3の数字を入力してください。")


def show_hp(monster, label):
    filled = (monster.hp * HP_BAR_WIDTH + monster.max_hp - 1) // monster.max_hp
    remaining = "#" * filled
    if remaining:
        remaining = f"\033[32m{remaining}\033[0m"
    bar = remaining + "-" * (HP_BAR_WIDTH - filled)
    print(f"{label} {monster.name} [{bar}] {monster.hp}/{monster.max_hp} HP")


def choose_action():
    while True:
        choice = input("[1] 攻撃  [2] 防御 > ").strip()
        if choice in ("1", "2"):
            return choice
        print("1か2を入力してください。")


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
