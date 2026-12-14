#!/usr/bin/env python3
from typing import Dict, Any

from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlataform


def show_card(info: Dict[str, Any]) -> None:
    print(f"{info['name']} (ID: {info['id']})")
    print(f"- Interfaces: {info['interfaces']}")
    print(f"- Rating: {info['rating']}")
    print(f"- Record: {info['record']}\n")


if __name__ == "__main__":
    print("=== DataDeck Tournament Platform ===\n")

    print("Registering Tournament Cards...")
    plataform = TournamentPlataform()

    dragon = TournamentCard("Fire Dragon", 7, "Uncommon",
                            "dragon_001", 1200, 8, 27)
    plataform.register_card(dragon)
    show_card(dragon.get_card_info())

    wizard = TournamentCard("Ice Wizard", 3, "Legendary",
                            "wizard_001", 1150, 23, 13)
    plataform.register_card(wizard)
    show_card(wizard.get_card_info())

    print("Creating tournament match...")
    print(f"Match result: "
          f"{plataform.create_match('dragon_001', 'wizard_001')}")

    print("\nTournament Leaderboard:")
    board = plataform.get_leaderboard()
    i = 1
    for card in board:
        print(f"{i}. {card.get_name()} - Rating: {card.get_rating()} "
              f"({card.get_record()[0]}, {card.get_record()[1]})")
        i += 1
    print("Plataform Report:")
    print(plataform.generate_tournament_report())

    print("\n=== Tournament Platform Successfully Deployed! === ")
    print("All abstract patterns working together harmoniously!")
