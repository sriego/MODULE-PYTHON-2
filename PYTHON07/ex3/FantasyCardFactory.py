from typing import Optional, Dict, Any, List

from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard, EFFECT_TYPE
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck
from ex3.CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    SUPPORTED_CARDS = {'creature': ['dragon', 'goblin'],
                       'spell': ['fireball'],
                       'artifact': ['mana_ring']}

    def create_creature(self, name_or_power: str) -> Optional[Card]:
        if "globin" == name_or_power:
            return CreatureCard("Goblin Warrior", 5, "Legendary", 6, 6)
        elif "dragon" == name_or_power:
            return CreatureCard("Fire Dragon", 5, 'Legendary', 7, 5)
        elif "enemy" == name_or_power:
            return CreatureCard("Enemy", 5, 'Common', 7, 5)
        return None

    def create_spell(self, name_or_power: str) -> Optional[Card]:
        if name_or_power == "fireball":
            return SpellCard("Lightning Bolt", 3,
                             "Uncommon", EFFECT_TYPE.DAMAGE)
        return None

    def create_artifact(self, name_or_power: str) -> Optional[Card]:
        if "mana_ring" == name_or_power:
            return ArtifactCard("Mana Ring", 2, "Common", 3,
                                "Permanent: +1 mana per turn")
        return None

    def create_themed_deck(self, size: int) -> Dict[str, Any]:
        deck = Deck()

        for card_type, values in FantasyCardFactory.SUPPORTED_CARDS.items():
            for value in values:
                if card_type == "creature":
                    card = self.create_creature(value)
                elif card_type == "spell":
                    card = self.create_spell(value)
                elif card_type == "artifact":
                    card = self.create_artifact(value)
                else:
                    card = None

                if card:
                    deck.add_card(card)
        deck.shuffle()
        return {"deck": deck.get_deck()[:size]}

    def get_supported_types(self) -> Dict[str, List[str]]:
        return FantasyCardFactory.SUPPORTED_CARDS
