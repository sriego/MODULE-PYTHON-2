#!/usr/bin/env python3
from ex2.EliteCard import EliteCard


if __name__ == "__main__":
    print("=== DataDeck Ability System ===")

    print("\nEliteCard capabilities:")
    print("- Card: ['play', 'get_card_info', 'is_playable']")
    print("- Combatable: ['attack', 'defend', 'get_combat_stats']")
    print("- Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']\n")

    print("Playing Arcane Warrior (Elite Card):\n")
    arcane = EliteCard("Arcane Warrior", 7, "Legendary", 5, 3, 4)
    print("Combat phase:")
    print(f"Attack result: {arcane.attack('Enem')}")
    print(f"Defense result: {arcane.defend(2)}")

    print("\nMagic phase:")
    print(f"Spell cast: {arcane.cast_spell('Fireball', ['Enemy1', 'Enemy2'])}")
    print(f"Mana channel: {arcane.channel_mana(3)}")
    print("\nMultiple interface implementation successful!")
