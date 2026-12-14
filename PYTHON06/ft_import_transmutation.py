#!/usr/bin/env python3
def full_import() -> None:
    import alchemy.elements

    print("Method 1 - Full module import:")
    print("alchemy.elements.create_fire(): " + alchemy.elements.create_fire())


def specific_import() -> None:
    from alchemy.elements import create_water

    print("Method 2 - Specific function import:")
    print("create_water(): " + create_water())


def aliased_import() -> None:
    from alchemy.potions import healing_potion as heal

    print("Method 3 - Aliased import:")
    print("heal(): " + heal())


def multiple_imports() -> None:
    from alchemy.elements import create_fire, create_earth
    from alchemy.potions import strength_potion

    print("Method 4 - Multiple imports: ")
    print("create_earth(): " + create_earth())
    print("create_fire(): " + create_fire())
    print("strength_potion(): " + strength_potion())


if __name__ == "__main__":
    print("=== Import Transmutation Mastery ===\n")

    full_import()
    print()
    specific_import()
    print()
    aliased_import()
    print()
    multiple_imports()

    print("\nAll imports transmutation methods mastered!")
