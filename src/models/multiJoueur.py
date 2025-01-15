from player import Player  
from timer import Timer

class MultiPlayer:

    # Initialisation de multiplayer et création des joueurs
    def __init__(self, player_names: list[str], timer: Timer):
        self.players = [Player(name=name, timer=timer) for name in player_names]  # Crée les joueurs à partir des noms
        self.current_player_index = 0  # Le premier joueur commence

    # retourne le joueur dont c'est le tour
    def getCurrentPlayer(self) -> Player:
        return self.players[self.current_player_index]


