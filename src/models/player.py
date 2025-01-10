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
            "errors": 0,
            "total_moles": 0,
        }

    # Ajouter des points au score du joueur
    def addPoints(self)-> int:
        self.score = self.score + 10 
        return self.score
    
    # Réduire le nombre de vies du joueur
    def lifeLess(self):
        self.life = self.life - 1

    # Gérer l'action du joueur l'orsqu'il cache un arUco
    def tapMole(self, position: int, mole_position: int) -> bool:  #bool utile pour faire apparaitre taupe morte ou nouvelle taupe
        # position = là ou l'utilisateur tape
        # mole_position = position de la taupe    
        reaction_time = self.timer.calculateInterval()
        self.stats["reaction_times"].append(reaction_time)

        if position == mole_position:
            self.addPoints()
            self.incrementMoles()
            return True
        else:
            self.lifeLess()
            self.stats["errors"] += 1
            return False
        
 
    # Incrémentation du nombre de taupe
    def incrementMoles(self):
        self.stats["total_moles"] += 1


    # Générer les statistique du joueur à la fin du jeu (vitesse moyenne )
    def calculateStatAveragePlayerSpeed(self) -> float:
        # si il n'y a pas de temps de réaction d'enregistré, on retourne 0.0 sinon on calcule la vitesse moyenne
        if not self.stats["reaction_times"]: 
            return 0.0
        # calcul de la vitesse moyenne de réaction
        return sum(self.stats["reaction_times"]) / len(self.stats["reaction_times"])
