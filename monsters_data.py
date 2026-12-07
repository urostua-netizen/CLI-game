from models import Monster
from skills import create_signature_skill


LIZARDMAN_ART = r"""       __
  ____/o \__
 /  _      _>
 \_/ \====/
   _/| /\ |__
  /__|/  \___/"""

DRAGON_ART = r"""  __/|/|   ト､ ト､
レwwﾟ )  j i / i＼
   ￣,ゝヽ/／  i ヽ
  ⊂⊂  ヾ⌒’Y’⌒ヽ
    (ヽ(  )ニフ
    (/  U"""

GOLEM_ART = r"""       ______
   ___| o  o |___
  /   |______|   \
 |  | /|____|\ |  |
 |__|/ |____| \|__|
      /__/\__\ """


PHOENIX_ART = r"""\ \__       /\       __/ /
 \   \_____/o >_____/   /
  \__   _  \_/  _   __/
     \_/ \__V__/ \_/
           /|\
          / | \
         ^  ^  ^"""

SLIME_ART = r"""       _______
     /         \
    /  o     o  \
   |      v      |
  /               \
  \__/\_______/\__/"""

MIMIC_ART = r"""    ______________
   /_____________/|
  /  v  v  v  v / |
 |    o      o  | /
 |__^__^__^__^__|/
  \____________/"""

WYVERN_ART = r"""    /\           /\
 __/  \__     __/  \__
/_/\_    \___/    _/\_\
     \___/ o\____/
        \___/>
     __/ / \_\
 ~~~<___/"""


def create_monsters():
    """対戦ごとに、HPが初期状態のモンスターを作る。"""
    monsters = [
        Monster("リザードマン", hp=36, attack=11, defense=4, art=LIZARDMAN_ART),
        Monster("ドラゴン", hp=30, attack=14, defense=3, art=DRAGON_ART),
        Monster("ゴーレム", hp=42, attack=9, defense=6, art=GOLEM_ART),
        Monster("フェニックス", hp=32, attack=13, defense=3, art=PHOENIX_ART),
        Monster("スライム", hp=48, attack=8, defense=3, art=SLIME_ART),
        Monster("ミミック", hp=28, attack=12, defense=7, art=MIMIC_ART),
        Monster("ワイバーン", hp=26, attack=16, defense=2, art=WYVERN_ART),
    ]
    for monster in monsters:
        monster.skills.append(create_signature_skill(monster.name))
    return monsters
