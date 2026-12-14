from enum import Enum
from typing import List, Dict, Any

from ex0.Card import Card, RARITY


class EFFECT_TYPE(Enum):
    DAMAGE = "damage"
    HEAL = "heal"
    BUFF = "buff"
    DEBUFF = "debuff"


class SpellCard(Card):
    TYPE = "Spell"

    def __init__(self, name: str, cost: int, rarity: RARITY,
                 effect_type: EFFECT_TYPE):
        super().__init__(name, cost, rarity)
        self.__effect_type = effect_type
        self.__used = False

    def resolve_effect(self, targets: List[Card]) -> Dict[str, Any]:
        description = "Unknown effect"
        match self.__effect_type:
            case EFFECT_TYPE.DAMAGE:
                description = "Deal 3 damage to target"
            case EFFECT_TYPE.HEAL:
                description = "Heal 3 points"
            case EFFECT_TYPE.BUFF:
                description = "Boost stats"
            case EFFECT_TYPE.DEBUFF:
                description = "Reduce target stats"
        return {"effect": description, "target": targets}

    """ overwrite card """
    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        played = super().play(game_state)
        if (self.is_playable(game_state.get("available_mana", 0))
                and not self.__used):
            effect = self.resolve_effect(game_state["targets"])["effect"]
            played.update({"effect": effect})
            self.__used = True
        elif self.__used:
            played.update({"effect": "Spell consumed"})
        return played

    def get_card_info(self) -> Dict[Any, Any]:
        info = super().get_card_info()
        info.update({"type effect": self.__effect_type, "used": self.__used})
        return info

    """ getters and setters """
    def get_effect_type(self) -> EFFECT_TYPE:
        return self.__effect_type

    def set_effect_type(self, effect_type: EFFECT_TYPE) -> None:
        self.__effect_type = effect_type
