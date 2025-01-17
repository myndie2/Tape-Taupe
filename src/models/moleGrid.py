import numpy as np 
from camera import Camera

class MoleGrid : 
    
    # index de la taupe dans la grille
    position_mole : int

    # grille contenant les taupes
    gridM : [ int ] # type: ignore
    
    # Compteur du nombre de taupes qui apparaissent 
    nb_mole : int 

    # Compteur du nombre de taupes mortes
    nb_mole_dead : int

    # initialisation d'une grille rempli de terrier vide (valeur 0) 
    def __init__(self):
        self.gridM = [0,0,0]
        self.position_mole = 3
        self.nb_mole = 0
        self.nb_mole_dead = 0
        self.camera = Camera()


    # indiquer l'état de la taupe 
    # true : taupe vivante (1)
    # false : taupe morte (-1)
    def is_alive(self):
        if self.position_mole  < 3 : 
            if self.gridM[self.position_mole] != 1 : 
               return False
            else : 
                return True

    # ajouter une taupe (valeur 1) à une position aléatoire
    def randomAppear(self) :
        #générer un entier aléatoire entre 0 et 2 pour déterminer la position de la taupe dans la grille
        self.position_mole = np.random.randint(0,3) # 3 est exlu


    # Modifier l'état de la taupe en "morte"
    def toBeTap(self) : 
        # parcourir le tableau comprenant les Aruco visibles
        for i in range(0,self.camera.detectAruco(Camera.frame).count) :
            # vérifier que la taupe est vivante et tapée
            if self.camera.detectAruco(Camera.frame)[i] !=  self.position_mole and self.is_alive() :
                self.gridM[self.position_mole] = -1
                self.nb_mole_dead +=1
    
    # Mettre à jour grille(apparition de trois terriers vides puis générer une taupe)
    # terrier vide : 0
    def updateGrid(self):
        # Mise à jour des terriersF
        if self.gridM[self.position_mole] == -1 : 
            self.gridM[self.position_mole] = 0
        self.randomAppear()
        self.nb_mole += 1









