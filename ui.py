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

        for skill in monster.skills:
            description = skill.description.format(power=skill.power)
            print(f"    固有技 {skill.name}（{skill.max_uses}回） - {description}")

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
        print(f"[{number}] {skill.name} Lv.{skill.level} (残{skill.uses}/{skill.max_uses})")
        print(f"    {skill.description.format(power=skill.power)}")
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


def show_matchup(player, cpu, stage):
    print(f"\n=== Stage {stage} / {stage - 1}連勝 ===")
    print(f"\nLv.{player.level} {player.name}（あなた） vs {cpu.name}（CPU）")
    for label, monster in (("あなた", player), ("CPU", cpu)):
        print(f"\n{label} {monster.name}")
        print(monster.art)


def show_battle_hp(player, cpu, stage):
    print()
    print(f"Stage {stage} | {stage - 1}連勝")
    show_hp(player, f"あなた Lv.{player.level}")
    show_hp(cpu, "CPU")


def show_guard(monster, hardened):
    if hardened:
        print(f"{monster.name}は硬化防御！ このターンの被ダメージを0にする。")
    else:
        print(f"{monster.name}は防御！ このターンの被ダメージを半分にする。")


def show_attack_warning(cpu, skill):
    print(f"予告！ {cpu.name}が「{skill.name}」を繰り出そうとしている！")


def show_counter_ready(monster, bonus):
    print(f"{monster.name}は反撃の構え！ 次のターンの攻撃ダメージ（通常攻撃・攻撃技） +{bonus}。")


def announce_attack(attacker):
    print(f"{attacker.name}の攻撃！", flush=True)
    time.sleep(WAIT_TIME)


def announce_skill(user, skill):
    description = skill.description.format(power=skill.power)
    print(f"{user.name}の{skill.name}！ {description}", flush=True)
    time.sleep(WAIT_TIME)


def show_heal(monster, amount):
    print(f"{monster.name}のHPが{amount}回復。残りHP {monster.hp}")


def show_hit(attacker, defender, damage, critical):
    if critical:
        print(f"{attacker.name}のクリティカル！")
    print(f"{defender.name}に{damage}ダメージ。残りHP {defender.hp}")


def pause_after_turn():
    time.sleep(TURN_WAIT_TIME)


def show_result(player, cpu, stage):
    show_battle_hp(player, cpu, stage)
    print("\nあなたの勝ち！" if player.hp > 0 else "\nCPUの勝ち！")


def show_exit():
    print("\nゲームを終了しました。")


def choose_level_up_reward(options):
    print("強化を1つ選んでください。")
    choices = {str(number): option for number, option in enumerate(options, start=1)}
    for number, option in choices.items():
        print(f"[{number}] {option}")
    while True:
        choice = input("強化を選んでください > ").strip()
        if choice in choices:
            return choices[choice]
        print("1〜3の数字を入力してください。")


def choose_skill_to_upgrade(monster):
    print("強化する技を選んでください。")
    choices = {str(number): skill for number, skill in enumerate(monster.skills, start=1)}
    for number, skill in choices.items():
        print(f"[{number}] {skill.name} Lv.{skill.level}（最大{skill.max_uses}回）")
    while True:
        choice = input("技の番号 > ").strip()
        if choice in choices:
            return choices[choice]
        print("表示された技の番号を入力してください。")


def choose_next_stage():
    while True:
        choice = input("\n[Enter] 次のステージ  [1] リザルトへ > ").strip()
        if choice in ("", "1"):
            return choice == ""
        print("Enterか1を選んでください。")


def choose_retry():
    while True:
        choice = input("[Enter] もう一度遊ぶ  [Q] 終了 > ").strip().lower()
        if choice in ("", "q"):
            return choice == ""
        print("EnterかQを選んでください。")


def show_exp(player, gained):
    print(f"経験値 +{gained}（{player.exp}/{player.next_exp}）")


def show_level_up(player):
    print(f"\n{player.name}が Lv.{player.level} にレベルアップ！")


def show_reward(message):
    print(message)


def show_run_result(player, wins):
    print(f"\n勝ち抜き戦終了。{wins}連勝 / 最終 Lv.{player.level}")
