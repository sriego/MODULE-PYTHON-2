#!/usr/bin/env python3
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine


if __name__ == "__main__":
    print("=== DataDeck Game Engine ===\n")

    print("Configuring Fantasy Card Game...")
    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()
    engine = GameEngine()
    engine.configure_engine(factory, strategy)

    print(f"Factory: {factory.__class__.__name__}")
    print(f"Strategy: {strategy.get_strategy_name()}")
    print(f"Available types {factory.get_supported_types()}")

    print("\nSimulating aggressive turn...")
    print(f"Hand {engine.get_hand()}")

    print("\nTurn execution:")
    print(f"Strategy: {strategy.get_strategy_name()}")
    print(f"Actions: {engine.simulate_turn()}")

    print(f"\nGame Resport: {engine.get_engine_status()}")

    print("\nAbstract Factory + Strategy Pattern: "
          "Maximum flexibility achieved!")
