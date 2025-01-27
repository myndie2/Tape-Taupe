import cv2

#Classe permettant de gérer l'aspect techniqie de la caméra et de détecter les marqueurs ArUco.
class Camera:
    def __init__(self, cam_id=1):
        # Configurer la caméra et le flux vidéo au démarrage du jeu.
        self.camera = cv2.VideoCapture(1,cv2.CAP_DSHOW)
        if not self.camera.isOpened():
            print("Impossible d'ouvrir la webcam.")
            exit()
        self.dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_1000)# 6X6_1000 aruco format
        self.parameters = cv2.aruco.DetectorParameters()
        self.detector = cv2.aruco.ArucoDetector(self.dictionary, self.parameters)

    # Capturer une image en temps réel
    def captureImg(self):
        ret, frame = self.camera.read()
        if not ret:
            print("Impossible de recevoir une nouvelle frame")
            #return ret, None
        return ret, frame
    
    # Analyser l'image pour détecter les ArUco visibles ou cachés.
    def analyzeImg(self, frame):
        marker_corners, marker_ids, _ = self.detector.detectMarkers(frame)
        return marker_corners, marker_ids

    # Détection du ArUco
    def detectAruco(self, frame):
        marker_corners, marker_ids = self.analyzeImg(frame)
        if marker_ids is not None and len(marker_corners) > 0:
            print("Marqueurs détectés : ", marker_ids.flatten())
            return True, marker_corners, marker_ids
        else:
            return False, None, None
        
    # When everything done, release the capture
    def release(self):
        self.camera.release()

# test de la camera, utilisé pour voir si les arUco sont bien positionnés
def test_detect_aruco():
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

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    test_detect_aruco()