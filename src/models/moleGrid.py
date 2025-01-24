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

    # indiquer l'état de la taupe
    # true : taupe vivante (1)
    # false : taupe morte (-1)
    def is_alive(self):
        if self.position_mole < 3:
            if self.gridM[self.position_mole] != 1:
                return False
            else:
                return True

    # ajouter une taupe (1) à une position aléatoire
    def randomAppear(self):
        # générer un entier aléatoire entre 0 et 2 pour déterminer la position de la taupe dans la grille
        self.position_mole = np.random.randint(0, 3)  # 3 est exclu
        self.gridM[self.position_mole] = 1
        return self.position_mole

    # Modifier l'état de la taupe en "morte"
    def toBeTap(self):
        # Capturez une nouvelle image depuis la caméra
        ret, frame = self.camera.captureImg()
        if not ret:
            print("Impossible de recevoir une nouvelle frame")
            return False
        is_aruco_detected, marker_corners, marker_ids = self.camera.detectAruco(frame)#identifiant caché par la camera
        detected_ids = marker_ids.flatten() if marker_ids is not None else []
        grid_player = GridPlayer()
        # Utilisez la méthode is_one_aruco_hidden pour vérifier les ArUco cachés
        hidden_id, position = grid_player.is_one_aruco_hidden()
        # Vérifiez que la taupe est vivante et tapée
        if position == self.position_mole and self.is_alive():
            self.gridM[self.position_mole] = -1
            self.nb_mole_dead += 1
            return True
        return False

    # Mettre à jour la grille (apparition de trois terriers vides(0) puis générer une taupe)
    def updateGrid(self):
        if self.position_mole >= 0 and self.position_mole < len(self.gridM):
            if self.gridM[self.position_mole] == -1:
                self.gridM[self.position_mole] = 0
        self.randomAppear()
        self.nb_mole += 1
        return self.gridM








