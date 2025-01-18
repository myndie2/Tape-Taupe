from timer import Timer
from camera import Camera
from playerGrid import GridPlayer
from moleGrid import MoleGrid
from typing import Optional

class Player:

    # nom du joueur
    name: str
    
    # score du joueur
    score: int

    # nombre de vie restante (3 vies au total)
    life: int

    # Initialisation du joueur
    def __init__(self, score: int, life: int):
        self.name = input("Entrez votre nom: ")
        self.score = 0
        self.life = 3
        self.stats = { # dictionnaire
            "reaction_times": [],
            "errors": 0,  #je sais pas si c'est utile
            "total_moles_tapees": 0,
        }

    # Ajouter des points au score du joueur
    def addPoints(self)-> int:
        self.score = self.score + 10 
        return self.score
    
    # Réduire le nombre de vies du joueur
    def lifeLess(self) -> Optional[int]:
        self.life = self.life - 1
        return self.life

    # Gérer l'action du joueur l'orsqu'il cache un arUco
    def tapMole(self, hidden_id: int, mole_position: int) -> bool: #si la position du aruco correspond a la place de la taupe apparu
    # Capture une image depuis la caméra
        ret, frame = Camera.captureImg()
        if not ret:
            print("Error capturing image.")
            return False

        # Détecter les ArUco dans l'image
        is_aruco_detected, marker_corners, marker_ids = Camera.detectAruco(frame)
        detected_ids = marker_ids.flatten() if marker_ids is not None else []

        # Vérifier si exactement un ArUco est caché
        hidden_id = GridPlayer.is_one_aruco_hidden(detected_ids)
        if hidden_id is None:
            self.lifeLess()
            self.stats["errors"] += 1
            return False

        # Mettre à jour les statistiques
        Timer.updateTimes()
        reaction_time = Timer.calculateInterval()
        self.stats["reaction_times"].append(reaction_time)

        # Vérifier si la position cachée correspond à la taupe
        if hidden_id == mole_position:  # Bonne taupe
            self.addPoints()
            self.incrementMoles()
            print(f"Correct! Hidden ArUco ID {hidden_id} matches the mole position {mole_position}.")
            return True
        else:  # Mauvaise taupe
            self.lifeLess()
            self.stats["errors"] += 1
            print(f"Wrong! Hidden ArUco ID {hidden_id} does not match the mole position {mole_position}.")
            return False

 
    # Incrémentation du nombre de taupe
    def incrementMoles(self):
        self.stats["total_moles_tapees"] += 1
        return self.stats["total_moles_tapees"]


    # Générer les statistique du joueur à la fin du jeu (vitesse moyenne )
    def calculateStatAveragePlayerSpeed(self) -> float:
        # si il n'y a pas de temps de réaction d'enregistré, on retourne 0.0 sinon on calcule la vitesse moyenne
        if not self.stats["reaction_times"]: 
            return 0.0
        # calcul de la vitesse moyenne de réaction
        return sum(self.stats["reaction_times"]) / len(self.stats["reaction_times"])


    # Générer les statistiques du joueur à la fin du jeu. Calcul du pourcentage de réussite
    def calculateStatPercentageSuccessPlayer(self) -> float:
        # si il n'y a pas de taupe qui ont été touchés (échec), on retourne 0.0 sinon on calcule le pourcentage de réussite
        if self.stats["total_moles_tapees"] == 0:
            return 0.0
        
        # Calcul du pourcentage de réussite basé sur les taupes correctement tapée
        return (self.stats["total_moles_tapees"] / MoleGrid.nb_mole) * 100
        # (self.stats["total_moles_tapees"] / self.stats["nombre total de taupes"]) * 100
