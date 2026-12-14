from typing import List, Dict, Any

from ex4.TournamentCard import TournamentCard


class TournamentPlataform:
    def __init__(self):
        self.__cards: Dict[str, TournamentCard] = dict()
        self.__matches_played = 0
        self.__status = "inactive"

    def register_card(self, card: TournamentCard) -> str:
        self.__cards.update({card.get_id(): card})

    def create_match(self, card1_id: str, card2_id: str) -> Dict[str, Any]:
        card1 = self.__cards.get(card1_id, None)
        card2 = self.__cards.get(card2_id, None)
        if card1 is None or card2 is None:
            raise ValueError("Card not found")
        winner = None
        loser = None
        rounds = 0
        self.__matches_played += 1
        self.__status = "active"
        while (card1.get_live() > 0 and card2.get_live() > 0):
            rounds += 1
            attack = card1.attack(card2)
            card2.defend(attack["damage"])
            if card2.get_live() == 0:
                winner = card1
                loser = card2
                break
            attack = card2.attack(card1)
            card1.defend(attack['damage'])
            if card1.get_live() == 0:
                winner = card2
                loser = card1
                break
        damage = winner.attack(loser)['damage'] * rounds
        winner.update_wins(damage)
        loser.update_losses(damage)
        return {'winner': winner.get_id(), 'loser': loser.get_id(),
                'winner_rating': winner.get_rating(),
                'loser_rating': loser.get_rating()}

    def get_leaderboard(self) -> List[TournamentCard]:
        board = list(self.__cards.values())
        board.sort(key=TournamentCard.get_rating, reverse=True)
        return board

    def generate_tournament_report(self) -> Dict[str, Any]:
        total_ranting = sum(c.get_rating() for c in self.__cards.values())
        total_cards = len(self.__cards)
        return {'total_cards': total_cards,
                'matches_played': self.__matches_played,
                'avg_rating': total_ranting / total_cards,
                'platform_status': self.__status}
