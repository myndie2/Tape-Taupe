import cv2

class Camera:
    def __init__(self, cam_id=1):
        # Configurer la caméra et le flux vidéo au démarrage du jeu.
        self.camera = cv2.VideoCapture(cam_id)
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
            return ret, None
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
