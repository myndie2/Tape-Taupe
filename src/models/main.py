import cv2
from camera import Camera
from playerGrid import GridPlayer
from moleGrid import MoleGrid
from interface import Interface
from player import Player
from timer import Timer
import time

# Mettre à jour l'affichage pour faire apparaitre une taupe vivante
def remove_mole(image, mole_position, player):
    image_path = "picture/imageSolo.png"
    image = Interface.show_grid(image_path)
    # Afficher les vies et le score
    image = Interface.show_life(image, player.life)
    Interface.show_score(player.score, image)
    return image

# Mettre à jour l'affichage pour faire apparaitre une taupe morte 
def remove_dead_mole(image, mole_position, player):
    image_path = "picture/imageSolo.png"
    image = Interface.show_grid(image_path)
    # Afficher les vies et le score
    image = Interface.show_life(image, player.life)
    Interface.show_score(player.score, image)
    return image

def main():
    image_path = "picture/fondVert.png"
    image = cv2.imread(image_path)
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return

    # Affichage du welcome
    image = Interface.welcome(image)

    # Initialisation de la grille du joueur
    grid_player = GridPlayer()

    # Affichage de la grille de jeu
    image_path2 = "picture/imageSolo.png"
    image = Interface.show_grid(image_path2)
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return

    # Initialisation des objets nécessaires au jeu
    player = Player(score=0, life=3)

    image = Interface.show_life(image, player.life)

    Interface.show_score(player.score, image)

    mole_grid = MoleGrid()

    timer = Timer()

    camera = Camera()

    time_sleep = player.time_sleep

    # Nombre de manches
    num_manches = 5
    current_manche = 0

    # Boucle principale du jeu
    while current_manche < num_manches and player.life > 0:
        # Démarrage du chronomètre (que au premier tour)
        if current_manche == 0:
            timer.startlimit()

        # Une taupe apparaît aléatoirement
        mole_position = mole_grid.randomAppear()
        mole_grid.nb_mole += 1
        image = Interface.show_mole(image, mole_position)

        # Afficher la taupe et vérifier si un ArUco est caché
        start_time = time.time()
        aruco_detected = False
        while time.time() - start_time < time_sleep and not aruco_detected:
            cv2.imshow("Game Base", image)
            if cv2.waitKey(1) & 0xFF == ord('q'): 
                break

            ret, frame = camera.captureImg()
            if not ret:
                print("Error capturing image.")
                continue

            is_aruco_detected, marker_corners, marker_ids = camera.detectAruco(frame)
            detected_ids = marker_ids.flatten() if marker_ids is not None else []

            # Vérifier si exactement un ArUco est caché
            hidden_id, position = grid_player.is_one_aruco_hidden()
            if hidden_id is not None:
                aruco_detected = True

        # Vérification si la bonne taupe a été tapée
        if aruco_detected:
            if player.tapMole(camera, grid_player, mole_grid.position_mole):
                # Enregistre le temps de réaction 
                reaction_time = player.record_reaction_time(start_time)
                # Bonne taupe tapée 
                image = Interface.show_hammer(image, mole_grid.position_mole)
                image = Interface.show_mole_dead(image, mole_grid.position_mole)
                timer.updateTimes()
                cv2.imshow("Game Base", image)
                cv2.waitKey(1000)
                image = remove_mole(image, mole_grid.position_mole, player)
            else:
                # Mauvaise taupe tapée
                image = Interface.show_hammer(image, position)
                cv2.imshow("Game Base", image)
                cv2.waitKey(1000)
                image = remove_dead_mole(image, mole_grid.position_mole, player)
        else:
            # Aucun ArUco détecté dans le temps imparti
            print("Aucun ArUco détecté pendant les 4 secondes.")
            cv2.imshow("Game Base", image)
            cv2.waitKey(1000)
            image = remove_mole(image, mole_grid.position_mole, player)

        # Incrémentation du nombre de manches
        current_manche += 1

    if player.life == 0:
        # Affichage du loser si le joueur n'a plus de vie
        image_path = "picture/fondVert.png"
        image = cv2.imread(image_path)
        image = Interface.show_loser(image)

    image_path = "picture/stat.png"
    image = cv2.imread(image_path)
    # Calcul des statistiques
    reussite = player.calculateStatPercentageSuccessPlayer(mole_grid.nb_mole)
    vitesseMoy = player.calculateStatAveragePlayerSpeed()

    # Affichage des statistiques
    image = Interface.show_stat(image, player.score, player.nb_taupe_tapee, reussite, vitesseMoy)
    

    # Affichage du finish 
    image_path = "picture/fondVert.png"
    image = cv2.imread(image_path)
    image = Interface.show_finish(image)

    cv2.imshow("Game Base", image)
    cv2.waitKey(0)  
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()


# Ancienne version du main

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