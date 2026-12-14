#!/usr/bin/env python3

from ex0.CreatureCard import CreatureCard

from ex1.Deck import Deck
from ex1.SpellCard import SpellCard, EFFECT_TYPE
from ex1.ArtifactCard import ArtifactCard


if __name__ == "__main__":
    print("=== DataDeck Deck Builder ===")

    print("\nBuilding deck with different card types...")
    deck = Deck()
    spell = SpellCard("Lightning Bolt", 3, "Uncommon", EFFECT_TYPE.DAMAGE)
    artifact = ArtifactCard("Mana Crystal", 2, "Common", 3,
                            "Permanent: +1 mana per turn")
    creature = CreatureCard("Fire Dragon", 7, 'Legendary', 7, 5)
    deck.add_card(spell)
    deck.add_card(artifact)
    deck.add_card(creature)
    stats = deck.get_deck_stats()
    print(f"Deck stats: {stats}\n")

    print("Drawing and playing cards:\n")
    for i in range(stats["total_cards"]):
        card = deck.draw_card()
        print(f"Drew: {card.get_name()} ({card.__class__.TYPE})")
        print(f"Play result "
              f"{card.play({'available_mana': 9, 'targets': []})}\n")

    print("Polymorphism in action: Same interface, different card behaviors!")
