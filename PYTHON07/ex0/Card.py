from abc import ABC, abstractmethod
from enum import Enum
from typing import Dict, Any


class RARITY(Enum):
    LEGENDARY = "Legendary",
    RARE = "Rare",
    UNCOMMON = "Uncommon"
    COMMON = "Common"


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: RARITY) -> None:
        self.__name = name
        self.__cost = cost
        self.__rarity = rarity

    @abstractmethod
    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        if self.is_playable(game_state.get("available_mana", 0)):
            return {"card_played": self.get_name(),
                    "mana_used": self.get_cost(),
                    "effect": None}

        return {"card_played": None,
                "mana_used": 0,
                "effect": None}

    def get_card_info(self) -> Dict[Any, Any]:
        return {"name": self.__name,
                "cost": self.__cost,
                "rarity": self.__rarity}

    @abstractmethod
    def TYPE(cls) -> str:
        raise NotImplementedError

    """ Normal methods """
    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.__cost

    """ Getters """
    def get_name(self) -> str:
        return self.__name

    def get_cost(self) -> int:
        return self.__cost

    def get_rarity(self) -> RARITY:
        return self.__rarity

    """ Setters """
    def set_name(self, name: str) -> None:
        self.__name = name

    def set_cost(self, cost: int) -> None:
        self.__cost = cost

    def set_rarity(self, rarity: RARITY) -> None:
        self.__rarity = rarity
