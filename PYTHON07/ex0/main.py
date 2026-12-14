#!/usr/bin/env python3
from ex0.CreatureCard import CreatureCard

if __name__ == "__main__":
    print("=== DataDeck Card Foundation ===\n")

    print("Testing Abstract Base Class Design:")
    fire_dragon_card = CreatureCard("Fire Dragon", 5, 'Legendary', 7, 5)
    print("\nCreatureCard Info:")
    print(fire_dragon_card.get_card_info())

    mana = 6
    print(f"\nPlaying Fire Dragon with {mana} mana available:")
    print(f"Playable: {fire_dragon_card.is_playable(mana)}")
    print(f"Play result: {fire_dragon_card.play({'available_mana': mana})}")

    print("\nFire Dragon attacks Goblin Warrior:")
    goblin_warrior_card = CreatureCard("Goblin Warrior", 5, "Legendary", 6, 6)
    print(f"Attack result: "
          f"{fire_dragon_card.attack_target(goblin_warrior_card)}")

    mana = 3
    print(f"\nTesting insufficient mana ({mana} available):")
    print(f"Playable: {goblin_warrior_card.is_playable(mana)}")

    print("\nAbstract pattern successfully demonstrated!")
