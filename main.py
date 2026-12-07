import random
from dataclasses import dataclass, field


SPECIAL_CHANCE = 0.20
HP_BAR_WIDTH = 20


@dataclass
class Monster:
    name: str
    hp: int
    attack: int
    defense: int
    max_hp: int = field(init=False)

    def __post_init__(self):
        self.max_hp = self.hp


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
    bar = "#" * filled + "-" * (HP_BAR_WIDTH - filled)
    print(f"{label} {monster.name} [{bar}] {monster.hp}/{monster.max_hp} HP")


def choose_action():
    while True:
        choice = input("[1] 攻撃  [2] 防御 > ").strip()
        if choice in ("1", "2"):
            return choice
        print("1か2を入力してください。")


def guard(monster):
    if random.random() < SPECIAL_CHANCE:
        print(f"{monster.name}は硬化防御！ このターンの被ダメージを0にする。")
        return 0
    print(f"{monster.name}は防御！ このターンの被ダメージを半分にする。")
    return 0.5


def attack(attacker, defender, damage_multiplier):
    damage = max(1, attacker.attack - defender.defense + random.randint(-2, 2))
    if random.random() < SPECIAL_CHANCE:
        damage *= 2
        print(f"{attacker.name}のクリティカル！")
    damage = int(damage * damage_multiplier)
    defender.hp = max(0, defender.hp - damage)
    print(f"{attacker.name}の攻撃！ {defender.name}に{damage}ダメージ。残りHP {defender.hp}")


def main():
    monsters = [
        Monster("リザードマン", hp=36, attack=11, defense=4),
        Monster("ドラゴン", hp=30, attack=14, defense=3),
        Monster("ゴーレム", hp=42, attack=9, defense=6),
    ]
    player = choose_monster(monsters)
    cpu = random.choice([monster for monster in monsters if monster is not player])
    print(f"\n{player.name}（あなた） vs {cpu.name}（CPU）")

    while player.hp > 0 and cpu.hp > 0:
        print()
        show_hp(player, "あなた")
        show_hp(cpu, "CPU")
        player_action = choose_action()
        cpu_action = random.choices(("1", "2"), weights=(3, 1))[0]

        # 防御は攻撃より先に適用し、ターンが終わると解除する。
        player_multiplier = guard(player) if player_action == "2" else 1
        cpu_multiplier = guard(cpu) if cpu_action == "2" else 1
        if player_action == "1":
            attack(player, cpu, cpu_multiplier)
        if cpu_action == "1" and cpu.hp > 0:
            attack(cpu, player, player_multiplier)

    print()
    show_hp(player, "あなた")
    show_hp(cpu, "CPU")
    print("\nあなたの勝ち！" if player.hp > 0 else "\nCPUの勝ち！")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nゲームを終了しました。")
