from typing import Dict, Any, List

from ex0.Card import Card, RARITY
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    TYPE = "Tournament"

    def __init__(self, name: str, cost: int, rarity: RARITY,
                 id: str, rating: int, damage: int, live: int):
        super().__init__(name, cost, rarity)
        self.__id = id
        self.__rating = rating
        self.__record = [0, 0]
        self.__damage = damage
        self.__live = live

    def get_tournament_stats(self) -> Dict[str, Any]:
        return self.get_card_info()

    """ overwrite card """
    def play(self, game_state: dict) -> dict:
        played = super().play(game_state)
        if self.is_playable(game_state.get("available_mana", 0)):
            played.update({"effect": "Elite unit summoned to battlefield"})
        else:
            played.update({"effect": None})

    def get_card_info(self) -> dict:
        return {"name": self.get_name(), "id": self.__id,
                "interfaces": ["Card", "Combatable", "Rankable"],
                "rating": self.__rating,
                "record": f"{self.__record[0]}-{self.__record[1]}"}

    """ implements rankable """
    def calculate_rating(self) -> int:
        return self.__rating

    def update_wins(self, wins: int) -> None:
        self.__rating += wins
        self.__record[0] += 1

    def update_losses(self, losses: int) -> None:
        self.__rating -= losses
        self.__record[1] += 1

    def get_rank_info(self) -> Dict[Any, Any]:
        return {"wins": self.__record[0], "losts": self.__record[1]}

    """ implements combatable """
    def attack(self, target: Card) -> Dict[str, Any]:
        return {"attacker": self.get_name(),
                "target": target.get_name(),
                "damage": self.__damage}

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        self.set_live(incoming_damage)
        return {"defender": self.get_name(),
                "damage_taken": incoming_damage,
                "alive": self.is_alive()}

    def get_combat_stats(self) -> Dict[str, Any]:
        return {"rating": self.__rating, "wins": self.__record[0],
                "losts": self.__record[1], "attack": self.__damage,
                "live": self.__live}

    """ getters """
    def get_id(self) -> int:
        return self.__id

    def get_rating(self) -> int:
        return self.__rating

    def get_live(self) -> int:
        return self.__live

    def is_alive(self) -> bool:
        return self.__live != 0

    def get_record(self) -> List[int]:
        return self.__record

    """ setters """
    def set_live(self, incoming_damage: int) -> None:
        if self.__live - incoming_damage < 0:
            self.__live = 0
        else:
            self.__live -= incoming_damage
