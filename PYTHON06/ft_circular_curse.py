#!/usr/bin/env python3

import alchemy.grimoire as gri

if __name__ == "__main__":
    print("=== Circular Curse Breaking ===\n")

    print("Testing ingredient validation:")
    print("validate_ingredients(\"fire air\"): " +
          gri.validate_ingredients("fire air"))
    print("validate_ingredients(\"dragon scales\"): " +
          gri.validate_ingredients("dragon scales"))

    print("\nTesting spell recording with validation:")
    print("record_spell(\"Fireball\", \"fire air\"): " +
          gri.record_spell("Fireball", "fire air"))
    print("record_spell(\"Dark Magic\", \"shadow\"): " +
          gri.record_spell("Dark Magic", "shadow"))

    print("\nTesting late import technique:")
    print("record_spell(\"Lightning\", \"air\"): " +
          gri.record_spell("Lightning", "air"))

    print("\nCircular dependency curse avoided using late imports!")
    print("All spells processed safely!")
