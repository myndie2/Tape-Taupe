from timer import Timer

class Player:

    # nom du joueur
    name: str
    
    # score du joueur
    score: int

    # nombre de vie restante (3 vies au total)
    life: int

    # Initialisation du joueur
    def _init_(self, name: str, score: int, life: int):
        self.name = name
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
    def lifeLess(self):
        self.life = self.life - 1

    # comment ça va etre géré ? il faut lier à la fonction de detection de Aruco, si aruco detecté alors faire marcher la fonction 
    # Gérer l'action du joueur l'orsqu'il cache un arUco
    def tapMole(self, position: int, mole_position: int) -> bool:  #bool utile pour faire apparaitre taupe morte ou nouvelle taupe
        # position = là ou l'utilisateur tape
        # mole_position = position de la taupe    
        timer.updateTimes()
        reaction_time = self.timer.calculateInterval()
        self.stats["reaction_times"].append(reaction_time)

        if position == mole_position: # l'utilisateur tape la bonne taupe
            self.addPoints()
            self.incrementMoles()
            return True
        else:   # l'utilisateur tape la mauvaise taupe
            self.lifeLess()
            self.stats["errors"] += 1
            return False

 
    # Incrémentation du nombre de taupe
    def incrementMoles(self):
        self.stats["total_moles_tapees"] += 1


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

        # problème ici, il faudrait récupérer le nombde de taupes aparraissant 
        # prendre la focntion de camille qui stocke le nombre de taupe 

        # Calcul du pourcentage de réussite basé sur les taupes correctement tapée
        return (self.stats["total_moles_tapees"] / self.stats["total_moles"]) * 100
        # (self.stats["total_moles_tapees"] / self.stats["nombre total de taupes"]) * 100