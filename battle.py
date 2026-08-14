from ex0 import FlameFactory, AquaFactory
from ex0.factory import CreatureFactory


def testing_factory(type_: CreatureFactory) -> None:

    print("Testing factory")
    base = type_.create_base()
    print(base.describe())
    print(base.attack())

    evolved = type_.create_evolved()
    print(evolved.describe())
    print(evolved.attack())


def testing_battle(type1: CreatureFactory, type2: CreatureFactory) -> None:

    print("Testing battle")
    first_type = type1.create_base()
    print(first_type.describe())
    print("vs.")
    second_type = type2.create_base()
    print(second_type.describe())
    print("fight!")
    print(first_type.attack())
    print(second_type.attack())


if __name__ == "__main__":
    testing_factory(FlameFactory())
    print()
    testing_factory(AquaFactory())
    print()
    testing_battle(FlameFactory(), AquaFactory())
