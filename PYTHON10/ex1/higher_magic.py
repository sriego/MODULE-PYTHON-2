#!/usr/bin/env python3
from typing import List, Callable, Any


def spell_combiner(spell1: Callable[..., Any], spell2: Callable[..., Any]
                   ) -> Callable[..., Any]:
    def combined(*args, **kwargs):
        return (spell1(*args, **kwargs),
                spell2(*args, **kwargs))
    return combined


def power_amplifier(base_spell: Callable[..., int], multiplier: int
                    ) -> Callable[..., Any]:
    def mult(*args, **kwargs):
        return base_spell(*args, **kwargs) * multiplier

    return mult


def conditional_caster(condition: Callable[..., Any], spell: Callable[..., Any]
                       ) -> Callable[..., Any]:
    def cond(*args, **kwargs):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        else:
            return "Spell fizzled"

    return cond


def spell_sequence(spells: List[Callable[..., Any]]) -> Callable[..., Any]:
    def seq(*args, **kwargs):
        return [spell(*args, **kwargs) for spell in spells]
    return seq


def test_spell_combiner():
    def fireball(kind: str):
        return f"Fireball hits {kind}"

    def heal(kind: str):
        return f"Heals {kind}"

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {combined('Dragon')}")


def test_power_amplifier():
    def fireball(power: int):
        return power

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(f"Power amplifier result: {mega_fireball(10)}")


def test_conditional_caster():
    def condition(power: int):
        return power > 42

    def spell(power: int):
        return f"Spell has {power} power"

    print("Testing conditional spell...")
    caster = conditional_caster(condition, spell)
    print(f"Conditional spell result if conditional is True: {caster(56)}")
    print(f"Conditional spell result if conditional is False: {caster(15)}")


def test_spell_sequence():
    def spell_damage(spell: str) -> str:
        return f"{spell}: Deal 3 damage to target"

    def spell_heal(spell: str) -> str:
        return f"{spell}: Restore 3 health"

    def spell_buff(spell: str) -> str:
        return f"{spell}: Increase attack by 2"

    def spell_debuff(spell: str) -> str:
        return f"{spell}: Decrease defense by 3"

    print("Testing spell sequence...")
    sequence = spell_sequence([spell_damage, spell_heal,
                               spell_buff, spell_debuff])
    print(f"Power amplifier result: {sequence("Fireball")}")


if __name__ == "__main__":
    test_spell_combiner()
    print()
    test_power_amplifier()
    print()
    test_conditional_caster()
    print()
    test_spell_sequence()
