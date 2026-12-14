#!/usr/bin/env python3
from typing import Callable, Any, List
import functools


def spell_reducer(spells: List[int], operation: str) -> int:
    from operator import add, mul

    operations = {'add': add, 'multiply': mul, 'max': max, 'min': min}

    op = operations.get(operation, None)

    return functools.reduce(op, spells) if op is not None else 0


def partial_enchanter(base_enchantment: Callable[..., Any]
                      ) -> dict[str, Callable[..., Any]]:
    enchantments = {"fire_enchant": functools.partial(base_enchantment,
                                                      power=50,
                                                      element='fire'),
                    "ice_enchant": functools.partial(base_enchantment,
                                                     power=50,
                                                     element='ice'),
                    "lightning_enchant": functools.partial(base_enchantment,
                                                           power=50,
                                                           element='lightning')
                    }
    return enchantments


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        return 0
    if n < 2:
        return n
    else:
        return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[..., Any]:
    @functools.singledispatch
    def general_spell(spell):
        return "Unknown spell"

    @general_spell.register(int)
    def _(spell):
        return f"{spell} damage spell"

    @general_spell.register(str)
    def _(spell):
        return f"{spell} enchantment"

    @general_spell.register(list)
    def _(spell):
        return f"{spell} multi-cast"

    return general_spell


def test_spell_reducer():
    print("Testing spell reducer...")
    spell_powers = [37, 10, 16, 46, 22, 22]
    print(f"Sum: {spell_reducer(spell_powers, 'add')}")
    print(f"Product: {spell_reducer(spell_powers, 'multiply')}")
    print(f"Max: {spell_reducer(spell_powers, 'max')}")
    print(f"Min: {spell_reducer(spell_powers, 'min')}")


def test_partial_enchanter():
    print("Testing partial enchanter...")

    def base_enchantment(target, power, element):
        return f'{target} was atack by {element} '\
                f'enchantment with {power} power'

    enchantment = partial_enchanter(base_enchantment)
    print(f"fire_enchant: {enchantment['fire_enchant']('Knight')}")
    print(f"ice_enchant: {enchantment['ice_enchant']('Wizard')}")
    print(f"lightning_enchant: {enchantment['lightning_enchant']('Dragon')}")


def test_memoized_fibonacci():
    print("Testing memoized fibonacci...")
    print(f"Fib(10) = {memoized_fibonacci(10)}")
    print(f"Fib(15) = {memoized_fibonacci(15)}")


def test_spell_dispatcher():
    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(f"int: {dispatcher(42)}")
    print(f"str: {dispatcher('Fireball')}")
    print(f"list: {dispatcher(['Fireball', 'Ligthning'])}")
    print(f"Unkown: {dispatcher(42.5)}")


if __name__ == "__main__":
    test_spell_reducer()
    print()
    test_partial_enchanter()
    print()
    test_memoized_fibonacci()
    print()
    test_spell_dispatcher()
