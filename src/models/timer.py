import time

class Timer:

    # temps ou la taupe précédente à été tapée
    lastMoleTime: float

    # temps ou la taupe actuelle à été tapée
    currentMoleTime: float

    # liste des intervalles de temps d'apparition des taupes
    stock_intervals: list[float]

    def __init__(self):
        self.last_mole_time = None  
        self.current_mole_time = None  
        self.start_time = None  
        self.time_limit = 60  
        self.stock_intervals = []  

    # démarrage du chronomètre
    def startlimit(self):
        # démarrage du chronomètre
        self.start_time = time.time()

    # calcule le temps écoulé
    def timelimit(self) -> float:
        # retoune 0.0 si le chronomètre n'a pas démarré 
        if self.start_time is None:
            return 0.0
        # retourne le temps écoulé depuis le début du niveau
        return time.time() - self.start_time
    

    # Calcule la vitesse moyenne du joueur (temps moyen entre deux taupes tapées)
    def calculateAverageSpeed(self) -> float:
        # si aucune taupe à été tapée, on retourne 0.0
        if not self.stock_intervals:
            return 0.0
        # calcul du temps moyen entre deux taupes tapées
        return sum(self.stock_intervals) / len(self.stock_intervals)
    

    # Calcule l'intervalle entre le moment où la taupe précédente a été tapée et le moment où la taupe actuelle a été tapée
    def calculateInterval(self) -> float:
        # si aucune taupe a été tapée, on retourne 0.0
        if self.last_mole_time is None or self.current_mole_time is None:
            return 0.0
        return self.current_mole_time - self.last_mole_time
    
    # Met à jour les temps pour la taupe actuelle et la taupe précédente et on stocke l'intervalle 
    def updateTimes(self):
        if self.current_mole_time is not None:
            # on sauvegarde l'ancien temps dans last_mole_time
            self.last_mole_time = self.current_mole_time
        self.current_mole_time = time.time()
        # Ajouter l'intervalle à la liste stock_intervals
        if self.last_mole_time is not None:
            interval = self.calculateInterval()
            self.stock_intervals.append(interval)

    #  Réinitialise les variables du chronomètre pour un nouveau niveau
    def reset(self):
        self.last_mole_time = None
        self.current_mole_time = None
        self.start_time = None
        self.stock_intervals.clear()
