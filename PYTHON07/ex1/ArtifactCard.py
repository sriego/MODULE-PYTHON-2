from typing import Dict, Any

from ex0.Card import Card, RARITY


class ArtifactCard(Card):
    TYPE = "Artifact"

    def __init__(self, name: str, cost: int, rarity: RARITY,
                 durability: int, effect: str) -> None:
        super().__init__(name, cost, rarity)
        self.__durability = durability
        self.__effect = effect

    def activate_ability(self) -> Dict[str, Any]:
        return {"effect": self.__effect,
                "activate": True}

    """ overwrite of card """
    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        played = super().play(game_state)

        if self.is_playable(game_state.get("available_mana", 0)):
            played.update({"effect": self.get_effect()})
        return played

    def get_card_info(self) -> Dict[Any, Any]:
        info = super().get_card_info()
        info.update({"durability": self.__durability, "effect": self.__effect})
        return info

    """ getters """
    def get_durability(self) -> int:
        return self.__durability

    def get_effect(self) -> str:
        return self.__effect

    """ setters """
    def set_durability(self, durability: int) -> None:
        if durability < 0:
            raise AttributeError("Error. Durability needs to be positive")
        self.__durability = durability

    def set_effect(self, effect: str) -> None:
        self.__effect = effect
