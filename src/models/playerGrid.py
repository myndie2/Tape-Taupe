import cv2
from camera import Camera

#La classe GridPlayer quin permet de gerer la grille de aruco sur la table du joueur.
# Elle verifie qu' un seul et UNIQUE aruco est caché sinon on enleve une vie.
import cv2
from camera import Camera

class GridPlayer:
    def __init__(self):
        # Create an instance of Camera
        self.camera = Camera(1)
        # Configuration of individual ArUco markers.
        id1 = input("Enter the first ArUco marker ID1: ")
        id2 = input("Enter the second ArUco marker ID2: ")
        id3 = input("Enter the third ArUco marker ID3: ")
        self.expected_ids = [int(id1), int(id2), int(id3)]
        print("Grid created with markers:", self.expected_ids)

# Fonction pour vérifier si exactement un des trois ArUco est caché
    def is_one_aruco_hidden(self):
        # Capturez une nouvelle image depuis la caméra
        ret, frame = self.camera.captureImg()
        if not ret:
            print("impossible de recevoir une nouvelle frame")
            return None, -1
        is_aruco_detected, marker_corners, marker_ids = self.camera.detectAruco(frame)
        detected_ids = marker_ids.flatten() if marker_ids is not None else []
        expected_ids = self.expected_ids
        hidden_id = None
        hidden_count = 0
        position = -1
        for index, id in enumerate(expected_ids):
            if id not in detected_ids:
                hidden_count += 1
                hidden_id = id
                position = index
        if hidden_count > 1:
            print("Plusieurs ArUco sont cachés -> Perdre une vie")
            return None, position
        if hidden_count == 1:
            print(f"Id de l'Aruco caché: {hidden_id}")
            return hidden_id, position #renvoi l'id de l'aruco caché et sa position
        else:
            print("Aucun Aruco n'est caché")
            return None, position #renvoi la position de l'aruco caché ou rien si aucun n'est caché