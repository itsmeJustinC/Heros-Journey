from dataclasses import dataclass, field

@dataclass
class PlayerState:
    name: str | None = None
    hp: int = 10
    max_hp: int = 10
