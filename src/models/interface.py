import cv2
import numpy as np

class Interface:
    # Fonction pour afficher l'image de base
    @staticmethod
    def show_grid(image_path):
        # Charger l'image principale
        image = cv2.imread(image_path)
        return image

    @staticmethod
    def show_life(image, lives_count):
        # Charger l'image des vies
        overlay_image = cv2.imread("vie.png", cv2.IMREAD_UNCHANGED)
        # Redimensionner l'image des vies
        overlay_image = cv2.resize(overlay_image, (50, 50))
        h, w = overlay_image.shape[:2]
        # Positions des vies
        positions = [
            (500, 615), # Première vie
            (559, 615), # Deuxième vie
            (617, 615), # Troisième vie
        ]
        for i in range(lives_count):
            x, y = positions[i]
            # Vérification si l'image contient une couche alpha (transparence)
            if overlay_image.shape[2] == 4:
                alpha_mask = overlay_image[:, :, 3] / 255.0 # Normaliser la transparence
                for c in range(3): # Appliquer pour les canaux RGB
                    image[y:y+h, x:x+w, c] = (
                        overlay_image[:, :, c] * alpha_mask +
                        image[y:y+h, x:x+w, c] * (1 - alpha_mask)
                    )
            else:
                image[y:y+h, x:x+w] = overlay_image[:, :, :3]
        return image

    @staticmethod
    def show_mole(image, index):
        # Charger l'image de la taupe
        mole_image = cv2.imread("taupe.png", cv2.IMREAD_UNCHANGED)
        # Redimensionner l'image des vies
        mole_image = cv2.resize(mole_image, (230, 230))
        h, w = mole_image.shape[:2]
        # Dimensions fixes des positions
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
        # Superposer l'image de la taupe avec transparence
        if mole_image.shape[2] == 4: # Si l'image de la taupe a une couche alpha
            alpha_mask = mole_image[:, :, 3] / 255.0 # Normaliser la transparence
            for c in range(3): # Appliquer pour les canaux RGB
                image[y:y+h, x:x+w, c] = (
                    mole_image[:, :, c] * alpha_mask +
                    image[y:y+h, x:x+w, c] * (1 - alpha_mask)
                )
        else:
            # Si l'image de la taupe n'a pas de transparence, on peut la placer directement
            image[y:y+h, x:x+w] = mole_image[:, :, :3]
        return image

    @staticmethod
    def show_mole_dead(image, index):
        # Charger l'image de la taupe
        mole_image = cv2.imread("taupeMorte.png", cv2.IMREAD_UNCHANGED)
        # Redimensionner l'image des vies
        mole_image = cv2.resize(mole_image, (230, 230))
        h, w = mole_image.shape[:2]
        # Dimensions fixes des positions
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
        # Superposer l'image de la taupe avec transparence
        if mole_image.shape[2] == 4: # Si l'image de la taupe a une couche alpha
            alpha_mask = mole_image[:, :, 3] / 255.0 # Normaliser la transparence
            for c in range(3): # Appliquer pour les canaux RGB
                image[y:y+h, x:x+w, c] = (
                    mole_image[:, :, c] * alpha_mask +
                    image[y:y+h, x:x+w, c] * (1 - alpha_mask)
                )
        else:
            # Si l'image de la taupe n'a pas de transparence, on peut la placer directement
            image[y:y+h, x:x+w] = mole_image[:, :, :3]
        return image

    @staticmethod
    def show_hammer(image, index):
        # Charger l'image du marteau
        hammer_image = cv2.imread("hammer.png", cv2.IMREAD_UNCHANGED)
        # Redimensionner l'image du marteau
        hammer_image = cv2.resize(hammer_image, (360, 300))
        # Convertir en BGRA si nécessaire
        if hammer_image.shape[2] == 3:
            hammer_image = cv2.cvtColor(hammer_image, cv2.COLOR_BGR2BGRA)
        # Rendre le blanc transparent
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
        # Vérifier si l'indice est valide
        if index not in [0, 1, 2]:
            print("Erreur : L'indice doit être 0, 1 ou 2.")
            return image
        # Récupérer la position correspondante
        x, y = positions[index]
        # Effectuer l'animation de rotation
        for angle in range(-20, 20, 5): # Animation de -30% à +30% par pas de 5
            # Créer une copie de l'image de fond
            frame = image.copy()
            # Appliquer la rotation
            h, w = hammer_image.shape[:2]
            center = (w // 2, h // 2)
            rotation_matrix = cv2.getRotationMatrix2D(center, angle, scale=1.0)
            rotated_hammer = cv2.warpAffine(
                hammer_image, rotation_matrix, (w, h), flags=cv2.INTER_LINEAR,
                borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)
            )
            # Récupérer la couche alpha mise à jour
            alpha_channel = rotated_hammer[:, :, 3]
            # Superposer l'image du marteau avec transparence
            for c in range(3): # Pour chaque canal de couleur (B, G, R)
                frame[y:y+h, x:x+w, c] = (
                    rotated_hammer[:, :, c] * (alpha_channel / 255.0) +
                    frame[y:y+h, x:x+w, c] * (1 - (alpha_channel / 255.0))
                )
            # Afficher l'image mise à jour dans la fenêtre principale
            cv2.imshow("Game Base", frame)
            # Attendre un moment pour animer la rotation
            if cv2.waitKey(50) & 0xFF == ord('q'): # Quitter si 'q' est pressé
                break
        # Retourner l'image mise à jour après l'animation
        return image

    @staticmethod
    def welcome(image, text="WELCOME"):
        # Récupérer les dimensions de l'image
        height, width = image.shape[:2]
        # Paramètres pour l'effet d'agrandissement
        font = cv2.FONT_HERSHEY_TRIPLEX
        color = (42, 42, 165) # Marron en BGR
        thickness = 5
        font_scale = 1 # Taille initiale du texte
        max_font_scale = 5 # Taille maximale du texte
        growth_rate = 0.2 # Vitesse d'agrandissement
        # Compteur de frames (environ 20 frames par seconde)
        frame_count = 0
        max_frames = 60 # Afficher pendant 3 secondes (60 frames à 20 fps)
        while frame_count < max_frames:
            # Copier l'image de fond pour ne pas la modifier directement
            frame = image.copy()
            # Calculer la taille du texte pour le centrer
            text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
            text_x = (width - text_size[0]) // 2
            text_y = (height + text_size[1]) // 2
            # Ajouter le texte sur l'image
            cv2.putText(frame, text, (text_x, text_y), font, font_scale, color, thickness)
            # Afficher l'image dans la fenêtre déjà ouverte
            cv2.imshow("Game Base", frame)
            # Agrandir progressivement le texte
            font_scale += growth_rate
            if font_scale > max_font_scale:
                font_scale = max_font_scale
            # Attendre 50 ms avant de mettre à jour
            if cv2.waitKey(50) & 0xFF == ord('q'):
                break
            # Incrémenter le compteur de frames
            frame_count += 1
        return image

    @staticmethod
    def show_finish(image, text="FINISH"):
        # Récupérer les dimensions de l'image
        height, width = image.shape[:2]
        # Paramètres pour l'effet d'agrandissement
        font = cv2.FONT_HERSHEY_TRIPLEX
        color = (42, 42, 165) # Marron en BGR
        thickness = 5
        font_scale = 1 # Taille initiale du texte
        max_font_scale = 5 # Taille maximale du texte
        growth_rate = 0.2 # Vitesse d'agrandissement
        # Compteur de frames (environ 20 frames par seconde)
        frame_count = 0
        max_frames = 60 # Afficher pendant 3 secondes (60 frames à 20 fps)
        while frame_count < max_frames:
            # Copier l'image de fond pour ne pas la modifier directement
            frame = image.copy()
            # Calculer la taille du texte pour le centrer
            text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
            text_x = (width - text_size[0]) // 2
            text_y = (height + text_size[1]) // 2
            # Ajouter le texte sur l'image
            cv2.putText(frame, text, (text_x, text_y), font, font_scale, color, thickness)
            # Afficher l'image dans la fenêtre déjà ouverte
            cv2.imshow("Game Base", frame)
            # Agrandir progressivement le texte
            font_scale += growth_rate
            if font_scale > max_font_scale:
                font_scale = max_font_scale
            # Attendre 50 ms avant de mettre à jour
            if cv2.waitKey(50) & 0xFF == ord('q'):
                break
            # Incrémenter le compteur de frames
            frame_count += 1
        return image

    @staticmethod
    def show_loser(image, text="LOSER"):
        # Récupérer les dimensions de l'image
        height, width = image.shape[:2]
        # Paramètres pour l'effet d'agrandissement
        font = cv2.FONT_HERSHEY_TRIPLEX
        color = (0, 0, 255) # Rouge en BGR
        thickness = 5
        font_scale = 1 # Taille initiale du texte
        max_font_scale = 5 # Taille maximale du texte
        growth_rate = 0.2 # Vitesse d'agrandissement
        # Compteur de frames (environ 20 frames par seconde)
        frame_count = 0
        max_frames = 60 # Afficher pendant 3 secondes (60 frames à 20 fps)
        while frame_count < max_frames:
            # Copier l'image de fond pour ne pas la modifier directement
            frame = image.copy()
            # Calculer la taille du texte pour le centrer
            text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
            text_x = (width - text_size[0]) // 2
            text_y = (height + text_size[1]) // 2
            # Ajouter le texte sur l'image
            cv2.putText(frame, text, (text_x, text_y), font, font_scale, color, thickness)
            # Afficher l'image dans la fenêtre déjà ouverte
            cv2.imshow("Game Base", frame)
            # Agrandir progressivement le texte
            font_scale += growth_rate
            if font_scale > max_font_scale:
                font_scale = max_font_scale
            # Attendre 50 ms avant de mettre à jour
            if cv2.waitKey(50) & 0xFF == ord('q'):
                break
            # Incrémenter le compteur de frames
            frame_count += 1
        return image

    @staticmethod
    def show_score(score, image):
        position=(560, 583)

        # Propriétés du texte
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 2
        color = (0, 0, 255)  # Rouge
        thickness = 3

        while True:
            # Copier l'image de fond pour ne pas la modifier directement
            frame = image.copy()

            # Affichage du score
            text = str(score)

            # Ecriture du texte sur l'image à la position spécifiée
            cv2.putText(frame, text, position, font, font_scale, color, thickness)

            # Afficher l'image dans la fenêtre déjà ouverte
            cv2.imshow("Game Base", frame)

            # Mettre à jour le score (simuler une modification pour le test)
            #score += 1  # Ceci est un exemple, à remplacer par une mise à jour réelle

            # Attendre 500 ms (ajuster pour la fréquence de mise à jour)
            if cv2.waitKey(500) & 0xFF == ord('q'):  # Quitter si 'q' est pressé
                break







#Pour afficher le finish:
            #image_path = "fondVert.png"  # Chemin vers l'image de fond de bienvenue
            #image = cv2.imread(image_path)  # Charger l'image de fond


    if __name__ == "__main__":
        # Charger l'image de base et l'écran de bienvenue
        image_path = "fondVert.png"  # Chemin vers l'image de fond de bienvenue
        image = cv2.imread(image_path)  # Charger l'image de fond

        if image is None:
            print("Erreur : Impossible de charger l'image de fond.")
        else:
            # Afficher l'écran de bienvenue
            image = welcome(image)

            # Charger l'image de jeu de base
            image_path2 = "imageSolo.png"  # Chemin vers l'image de fond de jeu
            image = show_grid(image_path2)

            if image is None:
                print("Erreur : Impossible de charger l'image de fond.")
            else:
                # Mettre à jour les vies et la taupe
                lives_count = 3  # Modifiez cette valeur pour tester (1, 2 ou 3)
                image = show_life(image, 3)
                image = show_mole(image, 1)
                image = show_mole_dead(image, 2)
                image = show_hammer(image, 2)

                image = show_score(100, image)

                image_path3 = "fondVert.png"  # Chemin vers l'image de fond de bienvenue
                image = cv2.imread(image_path3)  # Charger l'image de fond
                image = show_loser(image)

                # Afficher la fenêtre mise à jour (elle reste ouverte jusqu'à ce que l'utilisateur ferme)
                cv2.imshow("Game Base", image)
                cv2.waitKey(0)  # Attendre que l'utilisateur ferme la fenêtre
                cv2.destroyAllWindows()
