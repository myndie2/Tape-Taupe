#Classe à supprimer mais en discussion avec l'équipe pour savoir si on la garde ou pas

class Game : 
    # Score actuel du joueur
    currentScore : int 

    # Nombre de vie restante 
    remainingLife : int 

    # Niveau actuel 
    currentLevel : int 

    # Indique si le nombre de joueurs de la partie
    nbPlayer : int 

    def __init__(self) :
        self.currentScore = 0
        self.remainingLife = 3
        self.currentLevel = 1
        self.nbPlayer = input()



