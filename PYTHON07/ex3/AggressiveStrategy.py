from typing import List, Dict, Any

from ex0.Card import Card
from ex0.CreatureCard import CreatureCard

from ex1.SpellCard import SpellCard, EFFECT_TYPE

from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    def execute_turn(self, hand: List[Card],
                     battlefield: List[CreatureCard]) -> Dict[str, Any]:
        turn = {'cards_played': [], 'mana_used': 0,
                'targets_attacked': [], 'damage_dealt': 0}

        hand = [c for c in hand if c is not None]
        hand.sort(key=Card.get_cost)

        turn['mana_used'] = sum(e.get_cost() for e in battlefield)
        turn['targets_attacked'] = [e.get_name() for e in battlefield]

        cost = turn['mana_used']

        for card in hand:
            if cost - card.get_cost() >= 0:
                cost -= card.get_cost()
                turn['cards_played'].append(card.get_name())

                if isinstance(card, CreatureCard):
                    turn['damage_dealt'] += card.get_attack()
                elif (isinstance(card, SpellCard) and
                      card.get_effect_type() == EFFECT_TYPE.DAMAGE):
                    turn['damage_dealt'] += 4
            else:
                break

        return turn

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: List[CreatureCard]
                           ) -> List[CreatureCard]:
        available_targets.sort(key=CreatureCard.get_attack)
        return available_targets
