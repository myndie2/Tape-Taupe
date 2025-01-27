from player import Player  
from timer import Timer

#La classe multiJoueur permet de gérer plusiuers joueurs en meme temps dans la version bonus.
class MultiPlayer:
    def __init__(self, player_names: list[str], timer: Timer):
        self.players = [Player(name=name, timer=timer) for name in player_names]#cree joueurs defini par un nom
        self.current_player_index = 0  # Le premier joueur commence

    # retourne le joueur dont c'est le tour
    def getCurrentPlayer(self) -> Player:
        return self.players[self.current_player_index]

    # compare le score des joueurs et retourne le gagnant
    def compareScores(self) -> Player:
        gagnant = self.players[0]#initialise premier joueur comme etant le premier de la liste
        # on cherche le joueur ayant le score le plus élevé
        for player in self.players:
            if player.score > gagnant.score:
                gagnant = player
        return gagnant

    # alterne les tours entre les joueurs et retourne le joueur 
    def update(self) -> Player:
        # Passer au joueur suivant
        self.current_player_index = (self.current_player_index + 1) % len(self.players)
        return self.players[self.current_player_index]

    # retourne les scores par joueurs
    def getPlayerScores(self) -> dict:
        return {player.name: player.score for player in self.players} #dictionnaire {joueur:score}
