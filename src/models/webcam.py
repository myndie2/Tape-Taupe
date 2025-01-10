import cv2

camera=cv2.VideoCapture(0)
if(not(camera.isOpened())):
    print("Impossible d’ouvrir la webcam.")
    exit()

while(True):
#Captureframe-by-frame
    ret,frame=camera.read()

    if(not(ret)):
        print("Impossible␣de␣recevoir␣une␣nouvelle␣frame.␣Quitte...")
        break

# #Add text in the top-left corner of the image
#     cv2.putText(frame,"Smile, you’re filmed!",(75,50),cv2. #entre parenthese sont les coordonnees du placement du texte
#     FONT_HERSHEY_SIMPLEX,1,(0,255,0),2,cv2.LINE_AA)

    cv2.imshow('frame',frame)
    if(cv2.waitKey(1)==ord('q')):
        break
#When everything done,release the capture
camera.release()
cv2.destroyAllWindows()