from dataclasses import dataclass, field


@dataclass
class Monster:
    name: str
    hp: int
    attack: int
    defense: int
    art: str = ""
    max_hp: int = field(init=False)

    def __post_init__(self):
        self.max_hp = self.hp
