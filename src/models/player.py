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
        self.score = score
        self.life = life


    