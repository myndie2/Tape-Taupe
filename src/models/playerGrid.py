# 	gridP:tableau	grille pour gérer les arUco
import cv2
import numpy as np
from camera import Camera


class GridPlayer:
    def __init__(self):
        # Create an instance of Camera
        self.camera = Camera()
        # Configuration of individual ArUco markers.
        id1 = input("Enter the first ArUco marker ID: ")
        id2 = input("Enter the second ArUco marker ID: ") 
        id3 = input("Enter the third ArUco marker ID: ")
        # No need to use GridBoard_create; this function serves to set expected IDs.
        self.expected_ids = [id1, id2, id3]
        print("Grid created with markers:", self.expected_ids)

    def is_one_aruco_hidden(self, detected_ids):
        # Function to check if exactly one of the three ArUco markers is hidden.
        expected_ids_set = set(self.expected_ids)
        detected_ids_set = set(detected_ids)
        hidden_ids = expected_ids_set - detected_ids_set
        if len(hidden_ids) == 1:
            print(f"Hidden ArUco marker: {hidden_ids}")
            return True
        return False #faudra retourner une vie en moins car alors plusieurs arucos sont cachés

    def run(self):
        self.create_grid()

        while True:
            ret, frame = self.camera.captureImg()
            if not ret:
                print("Unable to receive a new frame")
                break

            # Check if an ArUco marker is visible.
            is_aruco_detected, marker_corners, marker_ids = self.camera.detectAruco(frame)
            print("ArUco detection:", is_aruco_detected)
            if is_aruco_detected:
                cv2.putText(frame, "Aruco detected", (75, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.aruco.drawDetectedMarkers(frame, marker_corners, marker_ids)

                # Check if exactly one ArUco marker is hidden.
                if self.is_one_aruco_hidden(marker_ids.flatten()):
                    cv2.putText(frame, "One Aruco hidden", (75, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            # Display the resulting frame.
            cv2.imshow('frame', frame)
            if cv2.waitKey(1) == ord('q'):
                break

        self.camera.release()
        cv2.destroyAllWindows()

def main():
    grid_player = GridPlayer()
    grid_player.run()

if __name__ == "__main__":
    main()
