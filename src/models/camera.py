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

def main():
    camera = Camera()
    frame = cv2.flip(frame,1)

    while True:
        # Capture frame-by-frame
        ret, frame = camera.captureImg()
        if not ret:
            break

        # Vérification si un marqueur ArUco est visible
        is_aruco_detected, marker_corners, marker_ids = camera.detectAruco(frame)
        print("Détection ArUco:", is_aruco_detected)
        if is_aruco_detected:
            cv2.putText(frame, "Aruco detecté", (75, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.aruco.drawDetectedMarkers(frame, marker_corners, marker_ids)

        # Display the resulting frame
        cv2.imshow('frame', frame)
        if cv2.waitKey(1) == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
