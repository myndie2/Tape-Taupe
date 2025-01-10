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

    # Ajouter des points au score du joueur
    def addPoints(self)-> int:
        self.score = self.score + 10 
        return self.score
    
    # Réduire le nombre de vies du joueur
    def lifeLess(self):
        self.life = self.life - 1

    # Gérer l'action du joueur l'orsqu'il cache un arUco
    def tapMole(self, position: int, correctPosition: int) -> bool:  #bool utile pour faire apparaitre taupe morte ou nouvelle taupe
        # position = là ou l'utilisateur tape
        # correctPosition = position de la taupe
        if position == correctPosition:
            self.addPoints()
            return True
        else:
            self.lifeLess()
            return False




    