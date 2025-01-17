import numpy as np 
from camera import Camera
from playerGrid import GridPlayer

class MoleGrid: 
    # index de la taupe dans la grille
    position_mole: int
    
    # Compteur du nombre de taupes qui apparaissent 
    nb_mole: int 

    # Compteur du nombre de taupes mortes
    nb_mole_dead: int

    # initialisation d'une grille remplie de terriers vides (valeur 0) 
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

    # ajouter une taupe (valeur 1) à une position aléatoire
    def randomAppear(self):
        # générer un entier aléatoire entre 0 et 2 pour déterminer la position de la taupe dans la grille
        self.position_mole = np.random.randint(0, 3)  # 3 est exclu
        self.gridM[self.position_mole] = 1  # Ajouter une taupe (valeur 1) à la position choisie
        return self.position_mole

    # Modifier l'état de la taupe en "morte"
    def toBeTap(self):
        # Capturez une nouvelle image depuis la caméra
        ret, frame = self.camera.captureImg()
        if not ret:
            print("Impossible de recevoir une nouvelle frame")
            return False

        # Obtenez les identifiants des ArUco détectés par la caméra
        is_aruco_detected, marker_corners, marker_ids = self.camera.detectAruco(frame)
        detected_ids = marker_ids.flatten() if marker_ids is not None else []

        # Créez une instance de GridPlayer
        grid_player = GridPlayer()

        # Utilisez la méthode is_one_aruco_hidden pour vérifier les ArUco cachés
        hidden_id, position = grid_player.is_one_aruco_hidden()

        # Vérifiez que la taupe est vivante et tapée
        if position == self.position_mole and self.is_alive():
            self.gridM[self.position_mole] = -1
            self.nb_mole_dead += 1
            return True
        return False

    # Mettre à jour la grille (apparition de trois terriers vides puis générer une taupe)
    # terrier vide : 0
    def updateGrid(self):
        # Mise à jour des terriers
        if self.position_mole >= 0 and self.position_mole < len(self.gridM):
            if self.gridM[self.position_mole] == -1:
                self.gridM[self.position_mole] = 0
        self.randomAppear()
        self.nb_mole += 1
        return self.gridM









