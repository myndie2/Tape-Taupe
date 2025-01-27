import numpy as np
from camera import Camera
from playerGrid import GridPlayer

# La classe MoleGrid permet de gérer les actions sur la grille de Taupe qui apparait donc sur l'écran de l'ordinateur.
class MoleGrid:
    position_mole: int#index de la taupe dans la grille
    nb_mole: int = 0 #compteur nb de taupes
    nb_mole_dead: int #compteur nb de taupes mortes
    # initialisation d'une grille de terriers vides
    def __init__(self):
        self.gridM = [0, 0, 0]
        self.position_mole = 3
        self.nb_mole = 0
        self.nb_mole_dead = 0
        self.camera = Camera()

    # ajouter une taupe (1) à une position aléatoire
    def randomAppear(self):
        # générer un entier aléatoire entre 0 et 2 pour déterminer la position de la taupe dans la grille
        self.position_mole = np.random.randint(0, 3)  # 3 est exclu
        self.gridM[self.position_mole] = 1
        return self.position_mole








