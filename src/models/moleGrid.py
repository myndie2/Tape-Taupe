
import numpy as np 

class moleGrid : 
    
    # index de la taupe dans la grille
    position_taupe : int | None

    # grille contenant les taupes
    gridM : []
    
    # Compteur du nombre de taupes qui apparaissent 
    nb_mole : int 

    # initialisation d'une grille rempli de terrier vide (valeur 0) 
    def __init__(self):
        self.gridM = [0,0,0]
        self.position_taupe = 3
        self.nb_mole = 0

    

    # indiquer l'état de la taupe 
    # true : taupe vivante (1)
    # false : taupe morte (-1)
    def est_vivante(self):
        if self.position_taupe  < 3 : 
            if self.gridM[self.position_taupe] != 1 : 
               return False
            else : 
                return True

    # ajouter une taupe (valeur 1) à une position aléatoire
    def randomAppear(self) :
        #générer un entier aléatoire entre 0 et 2 pour déterminer la position de la taupe dans la grille
        self.position_taupe = np.random.randint(0,3) # 3 est exlu


    # Modifier l'état de la taupe en "morte"
    def toBeTap(self) : 
        # vérifier que la taupe est vivante et tapée
        if camera ==  self.position_taupe and self.est_vivante() :
            self.gridM[self.position_taupe] = -1
    
    # Mettre à jour grille(apparition de trois terriers vides puis générer une taupe)
    # terrier vide : 0
    def updateGrid(self):
        # Mise à jour des terriersF
        if self.gridM[self.position_taupe] == -1 : 
            self.gridM[self.position_taupe] = 0
        self.randomAppear()
        self.nb_mole += 1









