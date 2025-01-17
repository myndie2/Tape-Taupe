import cv2
from camera import Camera

class GridPlayer:
    def __init__(self):
        # Create an instance of Camera
        self.camera = Camera(cam_id=1)
        # Configuration of individual ArUco markers.
        id1 = input("Enter the first ArUco marker ID1: ")
        id2 = input("Enter the second ArUco marker ID2: ")
        id3 = input("Enter the third ArUco marker ID3: ")
        self.expected_ids = [int(id1), int(id2), int(id3)]

        print("Grid created with markers:", self.expected_ids)
#le tableau va de 1 à 3
    def is_one_aruco_hidden(self):
        # Capturez une nouvelle image depuis la caméra
        ret, frame = self.camera.captureImg()
        if not ret:
            print("Unable to receive a new frame")
            return None, -1

        # Obtenez les identifiants des ArUco détectés par la caméra
        is_aruco_detected, marker_corners, marker_ids = self.camera.detectAruco(frame)
        detected_ids = marker_ids.flatten() if marker_ids is not None else []

        # Fonction pour vérifier si exactement un des trois ArUco est caché.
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
            print("Multiple ArUco markers are hidden. Losing one life.")
            return None, position
        
        if hidden_count == 1:
            print(f"Hidden ArUco marker: {hidden_id}")
            return hidden_id, position
        else:
            print("No ArUco marker is hidden.")
            return None, position

