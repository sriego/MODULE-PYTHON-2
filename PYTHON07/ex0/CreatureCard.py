from typing import Dict, Any

from ex0.Card import Card, RARITY


class CreatureCard(Card):
    TYPE = "Creature"

    def __init__(self, name: str, cost: int, rarity: RARITY,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        self.__attack = attack
        self.__health = health

    def attack_target(self, target: "CreatureCard") -> Dict[str, Any]:
        return {"attacker": self.get_name(),
                "target": target.get_name(),
                "damage_dealt": self.get_attack(),
                "combat_resolved": self.get_attack() >= target.get_health()}

    """ ovwerwrited of Card """
    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        played = super().play(game_state)
        if self.is_playable(game_state.get("available_mana", 0)):
            played.update({"effect": "Creature summoned to battlefield"})
        return played

    def get_card_info(self) -> Dict[str, Any]:
        info = super().get_card_info()
        info.update({"type": CreatureCard.TYPE,
                     "attack": self.__attack,
                     "health": self.__health})
        return info

    """ getters """
    def get_attack(self) -> int:
        return self.__attack

    def get_health(self) -> int:
        return self.__health

    """ setters """
    def set_attack(self, attack: int) -> None:
        if attack <= 0:
            raise AttributeError("Error. Attack needs to be positive")
        self.__attack = attack

    def set_health(self, health: int) -> None:
        if health <= 0:
            raise AttributeError("Error. Health needs to be positive")
        self.__health = health
