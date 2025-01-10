import cv2
# initCamera()			Configurer la caméra et le flux vidéo au démarrage du jeu.
def initCamera():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        print("Impossible d’ouvrir la webcam.")
        exit()
    return camera

#captureImg(frame : Frame)	Frame	PlayerGrid	Capturer une image en temps réel.		
def captureImg(camera):
#Captureframe-by-frame
    ret,frame=camera.read()
    if(not(ret)):
        print("Impossible␣de␣recevoir␣une␣nouvelle␣frame.␣Quitte...")
        return ret, None
    return ret, frame

# analyseImg(frame : Frame)	Frame	PlayerGrid	Analyser l’image pour détecter les ArUco visibles ou cachés.
def analyseImg(frame,detector):
    markerCorners, markerIds, _ = detector.detectMarkers(frame)
    return markerCorners, markerIds

# detectAruco(frame : Frame)	Frame	PlayerGrid	Détection du arUco 		
def detectAruco(frame, detector):
    markerCorners, markerIds = analyseImg(frame, detector)
    if len(markerCorners) > 0:
        print("Marqueurs détectés : ", markerIds)
        return True
    else:
        return False
					
# We use the 6X6_1000 aruco format
dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_1000)
# Default parameters to detect arucos
parameters = cv2.aruco.DetectorParameters()
# Detector instance
detector = cv2.aruco.ArucoDetector(dictionary, parameters)

camera = initCamera()

while True:
    # Capture frame-by-frame
    ret, frame = camera.read()
    if not ret:
        print("Impossible de recevoir une nouvelle frame. Quitte...")
        break


    # Vérification si un marqueur ArUco est visible
    isArucoDetected = detectAruco(frame, detector)
    print("Détection ArUco:", isArucoDetected)
    if isArucoDetected:
        cv2.putText(frame, "Aruco detecte!", (75, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Display the resulting frame
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) == ord('q'):
        break

# When everything done, release the capture
camera.release()
cv2.destroyAllWindows()