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

