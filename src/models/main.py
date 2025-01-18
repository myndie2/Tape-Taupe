import cv2
from camera import Camera
from playerGrid import GridPlayer
from moleGrid import MoleGrid
from interface import Interface
from player import Player
from timer import Timer
import time

def main():
    # Chargement de l'image fondVert.png
    image_path = "fondVert.png"
    image = cv2.imread(image_path)
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return

    # Affichage du welcome
    image = Interface.welcome(image)

    # Initialisation de la grille du joueur et demande des IDs des ArUco
    grid_player = GridPlayer()

    # Affichage de la grille de jeu
    image_path2 = "imageSolo.png"
    image = Interface.show_grid(image_path2)
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return

    # Initialisation du joueur
    player = Player(score=0, life=3)

    # Affichage des vies
    image = Interface.show_life(image, player.life)

    # Affichage du score
    Interface.show_score(player.score, image)

    # Initialisation de la grille de taupes
    mole_grid = MoleGrid()

    # Initialisation du chronomètre
    timer = Timer()

    # Nombre de manches
    num_manches = 5
    current_manche = 0

    while current_manche < num_manches and player.life > 0:
        # Démarrage du chronomètre (que au premier tour)
        if current_manche == 0:
            timer.startlimit()

        # Une taupe apparaît aléatoirement
        mole_position = mole_grid.randomAppear()
        image = Interface.show_mole(image, mole_position)

        # Vérification si la bonne taupe a été tapée
        hidden_id, position = grid_player.is_one_aruco_hidden()
        if player.tapMole(hidden_id, mole_grid.position_mole):
            # Bonne taupe tapée
            image = Interface.show_hammer(image, mole_grid.position_mole)
            timer.updateTimes()
        else:
            # Mauvaise taupe tapée
            image = Interface.show_mole_dead(image, mole_grid.position_mole)
            image = Interface.show_hammer(image, mole_grid.position_mole)
            image = Interface.show_life(image, player.life)

        # Mise à jour de l'affichage du score
        Interface.show_score(player.score, image)

        # Incrémentation du nombre de manches
        current_manche += 1

    # Fin du jeu
    if player.life == 0:
        # Affichage du loser
        image_path = "fondVert.png"
        image = cv2.imread(image_path)
        image = Interface.show_loser(image)

    # Affichage du finish
    image = Interface.show_finish(image)

    # Afficher la fenêtre mise à jour (elle reste ouverte jusqu'à ce que l'utilisateur ferme)
    cv2.imshow("Game Base", image)
    cv2.waitKey(0)  # Attendre que l'utilisateur ferme la fenêtre
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()




# from moleGrid import MoleGrid
# from player import Player
# from playerGrid import GridPlayer
# from timer import Timer
# from interface import Interface
# import time
# import cv2
# # from multiPlayer import MultiPlayer

# def main():
#     image_path = "fondVert.png"
#     image = cv2.imread(image_path)

#     # Initialisation
#     player = Player(score= 0, life= 3)
#     gridplayer = GridPlayer()
#     moleGrid = MoleGrid()
#     timer = Timer()

#     # Affichage de bienvenue dans le jeu puis affichage de l'interface avec la grille
#     while timer.start_time == None:
#         image = Interface.welcome(image)
#         image_path2 = "imageSolo.png"
#         image = Interface.show_grid(image_path2)

#         # Lancer le chronomètre dès qu'une taupe apparaît
#         timer.startlimit()
#         moleGrid.updateGrid()
#         while timer.current_mole_time != 120 or player.life != 0:
#             while player.tapMole(gridplayer.is_one_aruco_hidden(), moleGrid.position_mole) == True or player.lifeLess() == None:
#                 moleGrid.updateGrid()
#                 gridplayer.run()
#                 if gridplayer.is_one_aruco_hidden() == True and gridplayer.position == moleGrid.position_mole:
#                     Interface.show_hammer(image, moleGrid.position_mole)
#                     timer.sleep(3)
#                     player.addPoints()
#                     Interface.show_score(player.score, image)
#                     Interface.show_mole_dead(image, moleGrid.position_mole)
#                     timer.sleep(3)
#                     moleGrid.toBeTap()
#                 elif gridplayer.is_one_aruco_hidden() == True and gridplayer.position != moleGrid.position_mole:
#                     Interface.show_hammer(image, gridplayer.position)
#                     timer.sleep(3)
#                     Interface.show_life(image, player.life)
#                     timer.sleep(3)
#                     player.lifeLess()
#                 else:
#                     Interface.show_life(image, player.life)
#                     timer.sleep(3)
#                     player.lifeLess()

#         if player.life == 0:
#             Interface.show_loser()
#             time.sleep(3)
#         else:
#             Interface.show_finish()
#             time.sleep(3)
#         player.calculateStatAveragePlayerSpeed()
#         player.calculateStatPercentageSuccessPlayer()
#         Interface.show_stats()

# if __name__ == "__main__":
#     main()