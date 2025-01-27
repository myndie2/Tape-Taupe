import cv2
import numpy as np

#Classe permettant de gérer l'interface graphique du jeu.
class Interface:
    # Fonction pour afficher fond vert de base
    @staticmethod
    def show_grid(image_path):
        image = cv2.imread(image_path)
        return image

    @staticmethod
    def show_life(image, lives_count):#Affichage des vies
        overlay_image = cv2.imread("picture/vie.png", cv2.IMREAD_UNCHANGED)
        overlay_image = cv2.resize(overlay_image, (50, 50))
        h, w = overlay_image.shape[:2]
        positions = [
            (500, 615), # position p1ere vie
            (559, 615), # 2eme
            (617, 615), # 3eme
        ]
        for i in range(lives_count):
            x, y = positions[i]
            if overlay_image.shape[2] == 4:
                alpha_mask = overlay_image[:, :, 3] / 255.0
                for c in range(3):
                    image[y:y+h, x:x+w, c] = (
                        overlay_image[:, :, c] * alpha_mask +
                        image[y:y+h, x:x+w, c] * (1 - alpha_mask)
                    )
            else:
                image[y:y+h, x:x+w] = overlay_image[:, :, :3]
        return image
    

    @staticmethod
    def show_mole(image, index):# afficher image de la taupe
        mole_image = cv2.imread("picture/taupe.png", cv2.IMREAD_UNCHANGED)
        mole_image = cv2.resize(mole_image, (230, 230))
        h, w = mole_image.shape[:2]
        positions = [
            (185, 245), # Position taupe pour l'indice 1
            (490, 245), # Position taupe pour l'indice 2
            (783, 245), # Position taupe pour l'indice 3
        ]
        # Sélectionner la position correspondant à l'indice
        if index not in [0, 1, 2]:
            print("Erreur : L'indice doit être 0, 1 ou 2.")
            return image
        x, y = positions[index]
        if mole_image.shape[2] == 4:
            alpha_mask = mole_image[:, :, 3] / 255.0
            for c in range(3):
                image[y:y+h, x:x+w, c] = (
                    mole_image[:, :, c] * alpha_mask +
                    image[y:y+h, x:x+w, c] * (1 - alpha_mask)
                )
        else:
            image[y:y+h, x:x+w] = mole_image[:, :, :3]
        return image
    
    # Afficher l'image de la taupe morte
    @staticmethod
    def show_mole_dead(image, index):
        mole_image = cv2.imread("picture/taupeMorte.png", cv2.IMREAD_UNCHANGED)
        mole_image = cv2.resize(mole_image, (230, 230))
        h, w = mole_image.shape[:2]
        positions = [
            (185, 245), # Position pour l'indice 1
            (490, 245), # Position pour l'indice 2
            (783, 245), # Position pour l'indice 3
        ]
        # Sélectionner la position correspondant à l'indice
        if index not in [0, 1, 2]:
            print("Erreur : L'indice doit être 0, 1 ou 2.")
            return image
        x, y = positions[index]
        if mole_image.shape[2] == 4:
            alpha_mask = mole_image[:, :, 3] / 255.0
            for c in range(3):
                image[y:y+h, x:x+w, c] = (
                    mole_image[:, :, c] * alpha_mask +
                    image[y:y+h, x:x+w, c] * (1 - alpha_mask)
                )
        else:
            image[y:y+h, x:x+w] = mole_image[:, :, :3]
        return image

    # Afficher l'image du marteau
    @staticmethod
    def show_hammer(image, index):
        hammer_image = cv2.imread("picture/hammer.png", cv2.IMREAD_UNCHANGED)
        hammer_image = cv2.resize(hammer_image, (360, 300))
        if hammer_image.shape[2] == 3:
            hammer_image = cv2.cvtColor(hammer_image, cv2.COLOR_BGR2BGRA)
        lower_white = np.array([200, 200, 200, 0])
        upper_white = np.array([255, 255, 255, 255])
        mask = cv2.inRange(hammer_image, lower_white, upper_white)
        hammer_image[:, :, 3] = cv2.bitwise_not(mask)
        # Positions fixes pour les marteaux
        positions = [
            (185, 200), # Position pour l'indice 1
            (490, 200), # Position pour l'indice 2
            (783, 200), # Position pour l'indice 3
        ]
        if index not in [0, 1, 2]:
            print("Erreur : L'indice doit être 0, 1 ou 2.")
            return image
        x, y = positions[index]
        # Effectuer l'animation de rotation
        for angle in range(-20, 20, 5): 
            frame = image.copy()
            h, w = hammer_image.shape[:2]
            center = (w // 2, h // 2)
            rotation_matrix = cv2.getRotationMatrix2D(center, angle, scale=1.0)
            rotated_hammer = cv2.warpAffine(
                hammer_image, rotation_matrix, (w, h), flags=cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)
            )
            alpha_channel = rotated_hammer[:, :, 3]
            # Superposer l'image du marteau avec transparence
            for c in range(3): 
                frame[y:y+h, x:x+w, c] = (
                    rotated_hammer[:, :, c] * (alpha_channel / 255.0) +
                    frame[y:y+h, x:x+w, c] * (1 - (alpha_channel / 255.0))
                )
            cv2.imshow("Game Base", frame)
            if cv2.waitKey(50) & 0xFF == ord('q'): # Quitter si 'q' est pressé
                break
        return image

    @staticmethod
    # Afficher welcome 
    def welcome(image, text="WELCOME"):
        height, width = image.shape[:2]
        font = cv2.FONT_HERSHEY_TRIPLEX
        color = (42, 42, 165)
        thickness = 5
        font_scale = 1
        max_font_scale = 5 
        growth_rate = 0.2 
        frame_count = 0
        max_frames = 60
        while frame_count < max_frames:
            frame = image.copy()
            # centrer le texte
            text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
            text_x = (width - text_size[0]) // 2
            text_y = (height + text_size[1]) // 2
            cv2.putText(frame, text, (text_x, text_y), font, font_scale, color, thickness)
            cv2.imshow("Game Base", frame)
            # Agrandir progressivement le texte
            font_scale += growth_rate
            if font_scale > max_font_scale:
                font_scale = max_font_scale
            # arrêter l'affichage lorsque q est pressé
            if cv2.waitKey(50) & 0xFF == ord('q'):
                break
            frame_count += 1
        return image

    # Afficher Finish pour la fin de la partie
    @staticmethod
    def show_finish(image, text="FINISH"):
        height, width = image.shape[:2]
        font = cv2.FONT_HERSHEY_TRIPLEX
        color = (42, 42, 165) 
        thickness = 5
        font_scale = 1 
        max_font_scale = 5 
        growth_rate = 0.2 
        frame_count = 0
        max_frames = 60 
        while frame_count < max_frames:
            frame = image.copy()
            # Centrer le texte
            text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
            text_x = (width - text_size[0]) // 2
            text_y = (height + text_size[1]) // 2
            cv2.putText(frame, text, (text_x, text_y), font, font_scale, color, thickness)
            cv2.imshow("Game Base", frame)
            # Agrandir progressivement le texte
            font_scale += growth_rate
            if font_scale > max_font_scale:
                font_scale = max_font_scale
            # arrêter l'affichage lorsque q est pressé
            if cv2.waitKey(50) & 0xFF == ord('q'):
                break
            # Incrémenter le compteur de frames
            frame_count += 1
        return image

    # Afficher Loser lorsque la partie est perdue
    @staticmethod
    def show_loser(image, text="LOSER"):
        height, width = image.shape[:2]
        font = cv2.FONT_HERSHEY_TRIPLEX
        color = (0, 0, 255) 
        thickness = 5
        font_scale = 1 
        max_font_scale = 5 
        growth_rate = 0.2 
        frame_count = 0
        max_frames = 60 
        while frame_count < max_frames:
            frame = image.copy()
            # Centrer le texte
            text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
            text_x = (width - text_size[0]) // 2
            text_y = (height + text_size[1]) // 2
            cv2.putText(frame, text, (text_x, text_y), font, font_scale, color, thickness)
            cv2.imshow("Game Base", frame)
            # Agrandir progressivement le texte
            font_scale += growth_rate
            if font_scale > max_font_scale:
                font_scale = max_font_scale
            # arrêter l'image lorsque q est pressé
            if cv2.waitKey(50) & 0xFF == ord('q'):
                break
            frame_count += 1
        return image

    # Afichage du score 
    #@staticmethod
    #def show_score(score, image):
        #position=(560, 583)

        #font = cv2.FONT_HERSHEY_SIMPLEX
        #font_scale = 2
        #color = (0, 0, 255)  # Rouge
        #thickness = 3

        #while True:
            #frame = image.copy()
            # Affichage du score
            #text = str(score)
            #cv2.putText(frame, text, position, font, font_scale, color, thickness)
            #cv2.imshow("Game Base", frame)

            # Mettre à jour le score

            #if cv2.waitKey(500) & 0xFF == ord('q'):  # Quitter si 'q' est pressé
            #    break

    # Affichage du score
    @staticmethod
    def show_score(score, image):
        position = (560, 583)
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 2
        color = (0, 0, 255)  # Rouge
        thickness = 3

        # Ajout du score sur l'image
        text = str(score)
        cv2.putText(image, text, position, font, font_scale, color, thickness)

        return image

    
    @staticmethod
    def show_stat(image, score, nombreTaupe, reussite, vitesseMoy):
        position1 = (310, 270)
        position2 = (690, 355)
        position3 = (460, 450)
        position4 = (780, 527)

        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 2
        color = (0, 0, 255)  # Rouge
        thickness = 3

        while True:
            frame = image.copy()
            # Affichage du score
            text1 = str(score)
            text2 = str(nombreTaupe)
            text3 = f"{reussite:.2f}"  # Convertir le float en string avec 2 décimales
            text4 = f"{vitesseMoy:.2f}"  # Convertir le float en string avec 2 décimales
            cv2.putText(frame, text1, position1, font, font_scale, color, thickness)
            cv2.putText(frame, text2, position2, font, font_scale, color, thickness)
            cv2.putText(frame, text3, position3, font, font_scale, color, thickness)
            cv2.putText(frame, text4, position4, font, font_scale, color, thickness)
            cv2.imshow("Game Base", frame)

            # Mettre à jour le score

            if cv2.waitKey(500) & 0xFF == ord('q'):  # Quitter si 'q' est pressé
                break




if __name__ == "__main__":
    image_path = "fondVert.png"  
    image = cv2.imread(image_path)  

    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
    else:
        # Afficher l'écran de bienvenue
        image = welcome(image)

        # Charger l'image de jeu de base
        image_path2 = "multiJoueur.png"  
        image = show_grid(image_path2)

        if image is None:
            print("Erreur : Impossible de charger l'image de fond.")
        else:
            # Mettre à jour les vies et la taupe
            lives_count = 3  
            image = show_life(image, 3)
            image = show_mole(image, 1)
            image = show_mole_dead(image, 2)
            image = show_hammer(image, 2)

            image = show_score(100, image)

            image_path3 = "fondVert.png"  
            image = cv2.imread(image_path3)  
            image = show_loser(image)

            # Afficher la fenêtre de jeu de base
            cv2.imshow("Game Base", image)
            cv2.waitKey(0)  
            cv2.destroyAllWindows()
