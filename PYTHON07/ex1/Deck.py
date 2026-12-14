from typing import List, Dict, Any
import random

from ex0.Card import Card


class Deck:
    def __init__(self) -> None:
        self.__cards: Dict[str, Card] = dict()

    def add_card(self, card: Card) -> None:
        self.__cards.update({card.get_name(): card})

    def remove_card(self, card_name: str) -> bool:
        if card_name not in self.__cards.keys():
            return False
        del self.__cards[card_name]
        return True

    def shuffle(self) -> None:
        keys = list(self.__cards.keys())
        random.shuffle(keys)
        new_dict = dict()
        for key in keys:
            new_dict.update({key: self.__cards[key]})
        self.__cards = new_dict

    def draw_card(self) -> Card:
        card = list(self.__cards.values()).pop(0)
        self.remove_card(card.get_name())
        return card

    def get_deck_stats(self) -> Dict[str, Any]:
        types = dict()
        cost = 0
        len = 0
        for card in self.__cards.values():
            key = card.__class__.TYPE
            value = types.get(card.__class__.TYPE, 0) + 1
            types.update({key: value})
            cost += card.get_cost()
            len += 1
        stats = {'total_cards': len}
        stats.update(types)
        stats.update({'avg_cost': cost/len if len != 0 else 0})
        return stats

    """ getter """
    def get_deck(self) -> List[Card]:
        return list(self.__cards.values())
