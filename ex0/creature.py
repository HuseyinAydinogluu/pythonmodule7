from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type_: str) -> None:
        self.name = name
        self.type_ = type_

    @abstractmethod
    def attack(self) -> str:
        ...

    def describe(self) -> str:
        return f"{self.name} is a {self.type_} type Creature"


class September(Creature):
    def __init__(self) -> None:
        super().__init__("September", "Fire")

    def attack(self) -> str:
        return "September uses Ember!"


class Dracarys(Creature):
    def __init__(self) -> None:
        super().__init__("Dracarys", "Fire/Flying")

    def attack(self) -> str:
        return "Dracarys uses Dragon's Breath!"


class Nemo(Creature):
    def __init__(self) -> None:
        super().__init__("Nemo", "Water")

    def attack(self) -> str:
        return "Nemo uses Bubble Gun!"


class Kraken(Creature):
    def __init__(self) -> None:
        super().__init__("Kraken", "Water")

    def attack(self) -> str:
        return "Kraken uses  Tentacle Attack!"
