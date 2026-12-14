#!/usr/bin/env python3
from typing import Callable, Any
import functools
import time
import random


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Spell completed in {end-start} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable[..., Any]:

    def validator(func: Callable[..., Any]):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            i = func.__code__.co_varnames.index("power")
            if args[i] < min_power:
                return "Insufficient power for this spell"
            else:
                return func(*args, **kwargs)
        return wrapper
    return validator


def retry_spell(max_attempts: int) -> Callable[..., Any]:
    def retry(func: Callable[..., Any]):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            n = 0
            while n < max_attempts:
                try:
                    result = func(*args, **kwargs)
                except ValueError:
                    n += 1
                    print(f"Spell failed, retrying... ({n}/{max_attempts})")
                else:
                    return result
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return retry


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if not isinstance(name, str):
            return False
        if len(name) < 3:
            return False
        for leter in name:
            if not (leter == " " or
                    "a" <= leter <= "z" or
                    "A" <= leter <= "Z"):
                return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        if self.validate_mage_name(spell_name):
            return f"Successfully cast {spell_name} with {power} power"
        else:
            return f"Failed to cast {spell_name}"


def test_spell_timer():
    print("Testing spell timer...")

    @spell_timer
    def fireball():
        return "Fireball cast!"
    print(fireball())


def test_power_validator():
    print("Testing power validator...")

    @power_validator(42)
    def cast_tetrakarn(power: int):
        return f"Cast tetrakarn with {power} power done!"
    print(f"Validator Fail: {cast_tetrakarn(5)}")
    print(f"Validator Success: {cast_tetrakarn(43)}")


def test_retry_spell():
    print("Testing retry spell...")

    @retry_spell(5)
    def spell():
        if random.randint(0, 2) == 0:
            return "SPELL CASTED"
        else:
            raise ValueError
    print("First attempt:")
    print(spell())
    print(" Second attempt:")
    print(spell())
    print(" Third attempt:")
    print(spell())


def test_MageGuild():
    print("Testing MageGuild...")
    mg = MageGuild()
    print(f"Fail lenth name: {mg.cast_spell("Bo", 15)}")
    print(f"Fail type name: {mg.cast_spell(42, 15)}")
    print(f"Fail values accepted in name: {mg.cast_spell("Fireball1", 15)}")
    print(f"Fail min power: {mg.cast_spell("Fireball", 9)}")
    print(f"Success cast spell: {mg.cast_spell("Lightning", 15)}")


if __name__ == "__main__":
    test_spell_timer()
    print()
    test_power_validator()
    print()
    test_retry_spell()
    print()
    test_MageGuild()
