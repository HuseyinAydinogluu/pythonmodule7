from ex0.factory import CreatureFactory
from ex1.factory import HealingCreatureFactory, TransformCreatureFactory
from ex1.capability import HealCapability, TransformCapability


def testing_healingfactory(type_: CreatureFactory) -> None:
    print("Testing Creature with healing capability")
    print(" base:")
    first = type_.create_base()
    print(first.describe())
    print(first.attack())
    if isinstance(first, HealCapability):
        print(first.heal())
    print(" evolved:")
    second = type_.create_evolved()
    print(second.describe())
    print(second.attack())
    if isinstance(second, HealCapability):
        print(second.heal())


def testing_transformfactory(type__: CreatureFactory) -> None:
    print("Testing Creature with transform capability")
    print(" base:")
    tranform_base = type__.create_base()
    print(tranform_base.describe())
    print(tranform_base.attack())
    if isinstance(tranform_base, TransformCapability):
        print(tranform_base.transform())
        print(tranform_base.attack())
        print(tranform_base.revert())
    print(" evolved:")
    evolved = type__.create_evolved()
    print(evolved.describe())
    print(evolved.attack())
    if isinstance(evolved, TransformCapability):
        print(evolved.transform())
        print(evolved.attack())
        print(evolved.revert())


if __name__ == "__main__":
    testing_healingfactory(HealingCreatureFactory())
    print()
    testing_transformfactory(TransformCreatureFactory())
