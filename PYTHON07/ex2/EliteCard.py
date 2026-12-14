from typing import Dict, List, Any

from ex0.Card import Card, RARITY
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):
    TYPE = "Elite"

    def __init__(self, name: str, cost: int, rarity: RARITY,
                 damage: int, defense: int, mana: int):
        super().__init__(name, cost, rarity)
        self.__damage = damage
        self.__defense = defense
        self.__mana = mana

    """ overwrite comabatable """
    def attack(self, target: str) -> Dict[str, Any]:
        return {"attacker": self.get_name(),
                "target": target,
                "damage": self.__damage,
                "combat_type": "melee"}

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        return {"defender": self.get_name(),
                "damage_taken": incoming_damage,
                "damage_blocked": self.__defense,
                "still_alive": self.__defense >= incoming_damage}

    def get_combat_stats(self) -> Dict[str, Any]:
        return {"defense": self.__defense,
                "damage": self.__damage}

    """ overwrite magical """
    def cast_spell(self, spell_name: str,
                   targets: List[Any]) -> Dict[str, Any]:
        return {"cast": self.get_name(),
                "spell": spell_name,
                "targets": targets,
                "mana_used": self.__mana}

    def channel_mana(self, amount: int) -> Dict[str, Any]:
        self.__mana += amount
        return {"channeled": amount,
                "total_mana": self.__mana}

    def get_magic_stats(self) -> Dict[str, Any]:
        return {"mana": self.__mana}

    """ overwrite card """
    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        played = super().play(game_state)
        played.update({"effect": "Elite unit summoned to battlefield"})
        return played

    def get_card_info(self) -> Dict[str, Any]:
        info = super().get_card_info()
        info.update({"damage": self.__damage,
                     "defense": self.__defense,
                     "mana": self.__mana})
        return info

    """ getters """
    def get_damage(self) -> int:
        return self.__damage

    def get_defense(self) -> int:
        return self.__defense

    def get_mana(self) -> int:
        return self.__mana

    """ setters """
    def set_damage(self, damage: int) -> None:
        self.__damage = damage

    def set_defense(self, defense: int) -> None:
        self.__defense = defense

    def set_mana(self, mana: int) -> None:
        self.__mana = mana
