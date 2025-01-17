import cv2
import numpy as np
from camera import Camera
from game import Game

class GridPlayer:
    def __init__(self):
        # Create an instance of Camera
        self.camera = Camera()
        # Configuration of individual ArUco markers.
        id1 = input("Enter the first ArUco marker ID: ")
        id2 = input("Enter the second ArUco marker ID: ")
        id3 = input("Enter the third ArUco marker ID: ")
        # No need to use GridBoard_create; this function serves to set expected IDs.
        self.expected_ids = [int(id1), int(id2), int(id3)]
        self.remainingLife = 3  # Initialisation des vies restantes
        print("Grid created with markers:", self.expected_ids)

    def is_one_aruco_hidden(self, detected_ids):
        # Fonction pour vérifier si exactement un des trois ArUco est caché.
        expected_ids = self.expected_ids
        hidden_id = None  # Initialisation de l'identifiant caché
        hidden_count = 0  # Compteur du nombre d'ArUco cachés
        
        for id in expected_ids:
            if id not in detected_ids:
                hidden_count += 1
                hidden_id = id  # Stocke l'identifiant caché
        
        if hidden_count > 1:  # Si plus d'un ArUco est caché, on arrête la recherche
            print("Multiple ArUco markers are hidden. Losing one life.")
            self.remainingLife -= 1  # Enlever une vie
            print(f"Lives remaining: {self.remainingLife}")
            return None
        
        if hidden_count == 1:
            print(f"Hidden ArUco marker: {hidden_id}")  # Affiche l'identifiant de l'ArUco caché
            return hidden_id
        else:
            print("No ArUco marker is hidden.")
            return None

def main():
    grid_player = GridPlayer()

    while True:
        ret, frame = grid_player.camera.captureImg()
        if not ret:
            print("Unable to receive a new frame")
            break

        # Check if an ArUco marker is visible.
        is_aruco_detected, marker_corners, marker_ids = grid_player.camera.detectAruco(frame)
        print("ArUco detection:", is_aruco_detected)
        if is_aruco_detected:
            cv2.putText(frame, "Aruco detected", (75, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.aruco.drawDetectedMarkers(frame, marker_corners, marker_ids)

            # Check if exactly one ArUco marker is hidden.
            hidden_id = grid_player.is_one_aruco_hidden(marker_ids.flatten())
            if hidden_id:
                print(f"Detected hidden ArUco marker ID: {hidden_id}")
                cv2.putText(frame, f"Hidden Aruco ID: {hidden_id}" , (75, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Display the resulting frame.
        cv2.imshow('frame', frame)
        if cv2.waitKey(1) == ord('q'):
            break

    grid_player.camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
