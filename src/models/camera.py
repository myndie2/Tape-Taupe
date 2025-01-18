import cv2


class Camera:
    def __init__(self, cam_id=0):
        # Configurer la caméra et le flux vidéo au démarrage du jeu.
        self.camera = cv2.VideoCapture(0,cv2.CAP_DSHOW)
        if not self.camera.isOpened():
            print("Impossible d'ouvrir la webcam.")
            exit()
        # We use the 6X6_1000 aruco format
        self.dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_1000)
        # Default parameters to detect arucos
        self.parameters = cv2.aruco.DetectorParameters()
        # Detector instance
        self.detector = cv2.aruco.ArucoDetector(self.dictionary, self.parameters)

    def captureImg(self):
        # Capturer une image en temps réel
        ret, frame = self.camera.read()
        if not ret:
            print("Impossible de recevoir une nouvelle frame")
            #return ret, None
        return ret, frame

    def analyzeImg(self, frame):
        # Analyser l'image pour détecter les ArUco visibles ou cachés.
        marker_corners, marker_ids, _ = self.detector.detectMarkers(frame)
        return marker_corners, marker_ids

    def detectAruco(self, frame):
        # Détection du ArUco
        marker_corners, marker_ids = self.analyzeImg(frame)
        if marker_ids is not None and len(marker_corners) > 0:
            print("Marqueurs détectés : ", marker_ids.flatten())
            return True, marker_corners, marker_ids
        else:
            return False, None, None

    def release(self):
        # When everything done, release the capture
        self.camera.release()

def test_detect_aruco():
    # Initialisation de la caméra
    camera = Camera()

    print("Appuyez sur 'q' pour quitter le test.")
    
    while True:
        # Capture d'une image
        ret, frame = camera.captureImg()
        if not ret:
            print("Erreur : Impossible de capturer une image.")
            break

        # Détection des marqueurs ArUco
        detected, corners, ids = camera.detectAruco(frame)

        # Dessiner les marqueurs détectés sur l'image
        if detected:
            print(f"Marqueurs détectés : {ids.flatten()}")
            cv2.aruco.drawDetectedMarkers(frame, corners, ids)
        else:
            print("Aucun marqueur détecté.")

        # Afficher l'image capturée
        cv2.imshow("ArUco Detection", frame)

        # Quitter si l'utilisateur appuie sur 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Libération des ressources
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    test_detect_aruco()