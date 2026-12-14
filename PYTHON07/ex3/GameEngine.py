from typing import Dict, Any, List

from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.__factory = factory
        self.__strategy = strategy
        self.__hand = factory.create_themed_deck(3)
        self.__battlefield = [factory.create_creature("enemy")]
        self.__status = {'turns_simulated': 0,
                         'strategy_used': strategy.get_strategy_name(),
                         'total_damage': 0, 'cards_created': 3}

    def simulate_turn(self) -> Dict[str, Any]:
        if self.__factory is None or self.__strategy is None:
            raise ValueError("You need to do configure_engine")
        turn = self.__strategy.execute_turn(self.__hand["deck"],
                                            self.__battlefield)
        self.__status['turns_simulated'] += 1
        self.__status['total_damage'] += turn['damage_dealt']
        return turn

    def get_engine_status(self) -> Dict[Any, Any]:
        return self.__status

    """ getter """
    def get_hand(self) -> List[str]:
        return [f"{c.get_name()} ({c.get_cost()})"
                for c in self.__hand["deck"]]
