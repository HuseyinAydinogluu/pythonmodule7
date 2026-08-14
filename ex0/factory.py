from abc import ABC, abstractmethod
from .creature import Creature, September, Dracarys, Nemo, Kraken


class CreatureFactory(ABC):

    @abstractmethod
    def create_base(self) -> Creature:
        ...

    @abstractmethod
    def create_evolved(self) -> Creature:
        ...


class FlameFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return September()

    def create_evolved(self) -> Creature:
        return Dracarys()


class AquaFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return Nemo()

    def create_evolved(self) -> Creature:
        return Kraken()
