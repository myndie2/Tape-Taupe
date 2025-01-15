import cv2
import numpy as np
from player import Player


# Fonction pour ouvrir une image de fond et afficher les vies
def open_image(image_path, player):
    # Charger l'image principale (image de fond)
    image = cv2.imread(image_path)

    # Taille de l'image de fond (par exemple 600x800)
    height, width = image.shape[:2]

    # Charger l'image à superposer (vie.png)
    overlay_image = cv2.imread("vie.png", cv2.IMREAD_UNCHANGED)

    # Redimensionner l'image à superposer si nécessaire (par exemple, à 50x50 pixels)
    overlay_image = cv2.resize(overlay_image, (50, 50))

    # Obtenir les dimensions de l'image à superposer
    h, w = overlay_image.shape[:2]

    # Position des vies sur l'image
    x1, y1 = 500, 615
    x2, y2 = 559, 615
    x3, y3 = 617, 615

    # En fonction du nombre de vies du joueur, afficher les vies correspondantes
    if player.life == 3:
        image[y1:y1+h, x1:x1+w] = overlay_image[:, :, :3]  # Afficher la première vie
        image[y2:y2+h, x2:x2+w] = overlay_image[:, :, :3]  # Afficher la deuxième vie
        image[y3:y3+h, x3:x3+w] = overlay_image[:, :, :3]  # Afficher la troisième vie
    elif player.life == 2:
        image[y1:y1+h, x1:x1+w] = overlay_image[:, :, :3]  # Afficher la première vie
        image[y2:y2+h, x2:x2+w] = overlay_image[:, :, :3]  # Afficher la deuxième vie
    elif player.life == 1:
        image[y1:y1+h, x1:x1+w] = overlay_image[:, :, :3]  # Afficher la première vie

    # Afficher l'image dans une fenêtre
    cv2.imshow("Image with Overlay", image)

    # Attendre qu'une touche soit pressée pour fermer la fenêtre
    cv2.waitKey(0)
    cv2.destroyAllWindows()

player = Player(name="Player1", score=0, life=2)  # Création d'un joueur avec 2 vies
image_path = "imageSolo.png"  # Chemin de l'image de fond
open_image(image_path, player)