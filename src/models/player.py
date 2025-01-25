from typing import Optional
from camera import Camera
from timer import Timer
from playerGrid import GridPlayer
from moleGrid import MoleGrid
import time

# La classe Player permet de gérer les actions d'un joueur:
# Ajouter des points, réduire le nombre de vies, gérer l'action du joueur lorsqu'il cache un ArUco
# incrémenter le nombre de taupes, calculer les statistiques du joueur à la fin du jeu.

class Player:
    name: str
    score: int
    life: int #3 vies initialement
    nb_taupe_tapee : int = 0

    def __init__(self, score: int, life: int):
        self.name = input("Entrez votre nom: ")
        self.score = 0
        self.life = life
        self.reactions_times = [] # stocke les temps de réaction
        self.stats = {  # dictionnaire
            "reaction_times": [],
            "errors": 0,  # je sais pas si c'est utile
            "total_moles_tapees": 0,
        }

    # Ajouter des points au score
    def addPoints(self) -> int:
        self.score = self.score + 10
        return self.score

    # Réduire le nombre de vies
    def lifeLess(self) -> Optional[int]:
        self.life -= 1
        return self.life

    # Taper la taupe lorsqu'il cache un ArUco
    def tapMole(self, camera: Camera, grid_player: GridPlayer, mole_position: int) -> bool:  # si la position de l'ArUco correspond à la place de la taupe apparue
        # Capture une image depuis la caméra
        ret, frame = camera.captureImg()
        if not ret:
            print("Error capturing image.")
            return False
        # Détecter les ArUco dans l'image
        is_aruco_detected, marker_corners, marker_ids = camera.detectAruco(frame)
        detected_ids = marker_ids.flatten() if marker_ids is not None else []
        # Vérifier si exactement un ArUco est caché
        hidden_id, position = grid_player.is_one_aruco_hidden()
        if hidden_id is None:
            self.lifeLess()
            self.stats["errors"] += 1
            return False
        # Mettre à jour les statistiques
        #Timer.updateTimes()
        #reaction_time = Timer.calculateInterval()
        #self.stats["reaction_times"].append(reaction_time)

        # Vérifier si la position cachée correspond à la taupe
        if position == mole_position:  # Bonne taupe
            self.addPoints()
            self.incrementMoles()
            print(f"Correct! Hidden ArUco ID {hidden_id} matches the mole position {mole_position}.")
            return True
        else:  # Mauvaise taupe
            self.lifeLess()
            self.stats["errors"] += 1
            print(f"Wrong! Hidden ArUco ID {hidden_id} does not match the mole position {mole_position}.")
            return False

    # rajout nombre de taupes
    def incrementMoles(self):
        self.stats["total_moles_tapees"] += 1
        self.nb_taupe_tapee += 1
        return self.stats["total_moles_tapees"]

    #Statistiques du joueur à la fin du jeu (vitesse moyenne)
    #def calculateStatAveragePlayerSpeed(self) -> float:
    #   if not self.stats["reaction_times"]:
    #        return 0.0#pas de temps enregistrer
    #    return sum(self.stats["reaction_times"]) / len(self.stats["reaction_times"])

    # Statistiques du joueur à la fin du jeu (pourcentage de réussite)
    def calculateStatPercentageSuccessPlayer(self, nb_mole: int) -> float:
        if self.stats["total_moles_tapees"] == 0:#aucune taupe tapée
            return 0.0
        return (self.stats["total_moles_tapees"] / nb_mole) * 100

    
    def get_total_moles_tapees(self) -> int:
        return self.stats["total_moles_tapees"]
    
    def level(_level: int) -> int :
        if _level == 1:
            time_sleep = 3
        elif _level == 2:
            time_sleep = 2
        else : 
            time_sleep = 1
        return time_sleep

    # Enregistre le temps de réaction
    def record_reaction_time(self, start_time):
        reaction_time = time.time() - start_time
        self.reactions_times.append(reaction_time)
        return reaction_time
    
    # Calcule la vitesse moyenne de réaction du joueur 
    def calculateStatAveragePlayerSpeed(self):
        if not self.reactions_times:
            return 0
        return sum(self.reactions_times) / len(self.reactions_times)
