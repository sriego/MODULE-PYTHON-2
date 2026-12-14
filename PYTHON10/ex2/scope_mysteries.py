#!/usr/bin/env python3
from typing import Dict, Callable, Any


def mage_counter() -> Callable[[], int]:
    time_called = 0

    def count_times():
        nonlocal time_called
        time_called += 1
        return time_called

    return count_times


def spell_accumulator(initial_power: int) -> Callable[[int], Any]:
    total_power = initial_power

    def accumualte(power: int):
        nonlocal total_power
        total_power += power
        return total_power

    return accumualte


def enchantment_factory(enchantment_type: str) -> Callable[..., Any]:
    type = enchantment_type

    def specified_enchantment(item_name: str) -> str:
        return type + " " + item_name

    return specified_enchantment


def memory_vault() -> Dict[str, Callable[..., Any]]:
    vault = dict()

    def store(key: str, value: str):
        vault[key] = value

    def recall(key: str):
        return vault.get(key, "Memory not found")

    return {"store": store, "recall": recall}


def test_mage_counter():
    print("Testing mage counter...")
    mages = mage_counter()
    for i in range(1, 4):
        print(f"Call {i}: {mages()}")


def test_spell_accumulator():
    print("Testing spell accumulator...")
    spell = spell_accumulator(42)
    for power in [27, 7, 4]:
        print(f"Accumulated: {spell(power)}")


def test_enchantment_factory():
    print("Testing enchantment factory...")
    for type in ['Flowing', 'Windy', 'Frozen']:
        enchantment = enchantment_factory(type)
        names = ['Sword', 'Wand', 'Cloak', 'Armor']
        print(", ".join(enchantment(name) for name in names))


def test_memory_vault():
    print("Testing memory vault...")
    vault = memory_vault()
    vault['store']('Flowing', 'Sword')
    vault['store']('Earthen', 'Armor')

    print(f"Recall value Flowing: {vault['recall']('Flowing')}")
    print(f"Recall value Earthen: {vault['recall']('Earthen')}")
    print(f"Recall value Frozen: {vault['recall']('Frozen')}")


if __name__ == "__main__":
    print()
    test_mage_counter()
    print()
    test_spell_accumulator()
    print()
    test_enchantment_factory()
    print()
    test_memory_vault()
    print()
