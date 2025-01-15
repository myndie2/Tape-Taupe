
import numpy as np 

class moleGrid : 
    
    # index de la taupe dans la grille
    position_taupe : int | None

    # grille contenant les taupes
    gridM : []

    # initialisation d'une grille rempli de terrier vide (valeur 0) 
    def __init__(self):
        self.gridM = [0,0,0]
        self.position_taupe = 3


    # indiquer l'état de la taupe 
    # true : taupe vivante (1)
    # false : taupe morte (0)
    def est_vivante(self):
        if self.position_taupe  < 3 : 
            if self.gridM[self.position_taupe] != 1 : 
               return True
            else : 
                return False

    # ajouter une taupe (valeur 1) à une position aléatoire
    def randomAppear(self) :
        #générer un entier aléatoire entre 0 et 2 pour déterminer la position de la taupe dans la grille
        self.position_taupe = np.random.randint(0,3) # 3 est exlu


    # Modifier l'état de la taupe en "morte"
    def toBeTap() : 
        # vérifier que la taupe est vivante et tapée
        if camera ==  self.position_taupe and 





