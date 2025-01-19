import time

# La classe Timer permettant de gérer le chronomètre du jeu et de calculer la vitesse moyenne du joueur qui servira aux statistiques de celui-ci.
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
        self.start_time = time.time()

    # calcule le temps écoulé depuis le début du niveau
    def timelimit(self) -> float:
        if self.start_time is None:
            return 0.0#chrono n'a pas demarré
        return time.time() - self.start_time
    

    # Calcule la vitesse moyenne du joueur (temps moyen entre deux taupes tapées)
    def calculateAverageSpeed(self) -> float:
        if not self.stock_intervals:
            return 0.0 #aucune taupe n'a été tapée
        return sum(self.stock_intervals) / len(self.stock_intervals)
    

    # Calcule l'intervalle entre le moment où la taupe précédente a été tapée et le moment où la taupe actuelle a été tapée
    def calculateInterval(self) -> float:
        if self.last_mole_time is None or self.current_mole_time is None:
            return 0.0 #aucune taupe a été tapée
        return self.current_mole_time - self.last_mole_time
    
    # Met à jour les temps pour la taupe actuelle et la taupe précédente 
    def updateTimes(self):
        if self.current_mole_time is not None:
            # on sauvegarde l'ancien temps dans last_mole_time
            self.last_mole_time = self.current_mole_time
        self.current_mole_time = time.time()
        # Ajouter l'intervalle à la liste stock_intervals
        if self.last_mole_time is not None:
            interval = self.calculateInterval()
            self.stock_intervals.append(interval)#stocke intervalle

    #  Réinitialisation des chronoes pour un nouveau niveau
    def reset(self):
        self.last_mole_time = None
        self.current_mole_time = None
        self.start_time = None
        self.stock_intervals.clear()
