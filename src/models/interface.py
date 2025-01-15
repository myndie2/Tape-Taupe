import cv2
import numpy as np
from player import Player  # Assurez-vous que cette classe est correcte et accessible

# Fonction pour afficher l'image de base
def display_base_image(image_path):
    # Charger l'image principale (image de fond)
    image = cv2.imread(image_path)

    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return None

    # Afficher l'image de base dans une fenêtre
    cv2.imshow("Game Base", image)
    # Attendre une touche pour fermer la fenêtre
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return image


def update_lives(image, lives_count):
    # Charger l'image des vies
    overlay_image = cv2.imread("vie.png", cv2.IMREAD_UNCHANGED)
    
    if overlay_image is None:
        print("Erreur : Impossible de charger l'image des vies.")
        return
    
    # Redimensionner l'image des vies
    overlay_image = cv2.resize(overlay_image, (50, 50))
    h, w = overlay_image.shape[:2]

    # Positions des vies
    positions = [
        (500, 615),  # Première vie
        (559, 615),  # Deuxième vie
        (617, 615),  # Troisième vie
    ]

    for i in range(lives_count):
        x, y = positions[i]

        # Vérification si l'image contient une couche alpha (transparence)
        if overlay_image.shape[2] == 4:
            alpha_mask = overlay_image[:, :, 3] / 255.0  # Normaliser la transparence
            for c in range(3):  # Appliquer pour les canaux RGB
                image[y:y+h, x:x+w, c] = (
                    overlay_image[:, :, c] * alpha_mask +
                    image[y:y+h, x:x+w, c] * (1 - alpha_mask)
                )
        else:
            image[y:y+h, x:x+w] = overlay_image[:, :, :3]

    # Afficher l'image mise à jour
    cv2.imshow("Game Base", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Exemple d'utilisation
if __name__ == "__main__":
    # Charger l'image de fond
    image_path = "imageSolo.png"  # Chemin vers l'image de fond
    image = cv2.imread(image_path)
    
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
    else:
        # Tester avec différentes vies
        lives_count = 1 # Modifiez cette valeur pour tester (1, 2 ou 3)
        update_lives(image, lives_count)