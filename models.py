from dataclasses import dataclass, field


@dataclass
class Skill:
    name: str
    description: str
    skill_type: str
    power: int
    max_uses: int
    level: int = 1
    uses: int = field(init=False)

    def __post_init__(self):
        self.uses = self.max_uses


@dataclass
class Monster:
    name: str
    hp: int
    attack: int
    defense: int
    art: str = ""
    skills: list[Skill] = field(default_factory=list)
    level: int = 1
    exp: int = 0
    next_exp: int = 100
    max_hp: int = field(init=False)

    def __post_init__(self):
        self.max_hp = self.hp

    def reset_skills(self):
        for skill in self.skills:
            skill.uses = skill.max_uses
