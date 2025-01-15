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



    # compare le score des joueurs et retourne le gagnant (celui avec le score le plus élevé)
    def compareScores(self) -> Player:
        # Initialise le joueur gagnant comme étant le premier de la liste
        gagnant = self.players[0]
        # on cherche le joueur ayant le score le plus élevé
        for player in self.players:
            if player.score > gagnant.score:
                gagnant = player
        return gagnant

    # alterne les tours entre les joueurs et retourne le joueur 
    def update(self) -> Player:
        # Passer au joueur suivant
        # utilisation du modulo pour gérer la transition entre la fin et le début de la liste de manière automatique, sans besoin de vérifier manuellement si on dépasse la longueur
        self.current_player_index = (self.current_player_index + 1) % len(self.players)
        return self.players[self.current_player_index]

    # retourne les scores par joueurs
    def getPlayerScores(self) -> dict:
        # on génère un dictionnaire {joueur:score}
        return {player.name: player.score for player in self.players}
