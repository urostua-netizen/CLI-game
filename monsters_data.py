from models import Monster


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


def create_monsters():
    """対戦ごとに、HPが初期状態のモンスターを作る。"""
    return [
        Monster("リザードマン", hp=36, attack=11, defense=4, art=LIZARDMAN_ART),
        Monster("ドラゴン", hp=30, attack=14, defense=3, art=DRAGON_ART),
        Monster("ゴーレム", hp=42, attack=9, defense=6, art=GOLEM_ART),
    ]
