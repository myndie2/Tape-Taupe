import cv2
from camera import Camera
from playerGrid import GridPlayer
from moleGrid import MoleGrid
from interfaceMultiplayer import InterfaceMultiplayer
from player import Player
from timer import Timer
from audio import Audio
import time
import threading

# Mettre à jour l'affichage pour faire apparaitre une taupe vivante
def remove_mole(image, mole_position, player1, player2):
    image_path = "picture/imageMultiplayer.png"
    image = InterfaceMultiplayer.show_grid(image_path)
    # Afficher les vies et le score
    image = InterfaceMultiplayer.show_life(image, player1.life)
    image = InterfaceMultiplayer.show_life2(image, player2.life)
    image = InterfaceMultiplayer.show_score(player1.score, player1.name, image)
    image = InterfaceMultiplayer.show_score2(player2.score, player2.name, image)
    return image

# Mettre à jour l'affichage pour faire apparaitre une taupe morte 
def remove_dead_mole(image, mole_position, player1, player2):
    image_path = "picture/imageMultiplayer.png"
    image = InterfaceMultiplayer.show_grid(image_path)
    # Afficher les vies et le score
    image = InterfaceMultiplayer.show_life(image, player1.life)
    image = InterfaceMultiplayer.show_life2(image, player2.life)
    image = InterfaceMultiplayer.show_score(player1.score, player1.name, image)
    image = InterfaceMultiplayer.show_score2(player2.score,player2.name, image)
    return image

def main():
    image_path = "picture/fondVert.png"
    image = cv2.imread(image_path)
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return

    # Affichage du message de bienvenue
    image = InterfaceMultiplayer.welcome(image)

    grid_player1 = GridPlayer()
    grid_player2 = GridPlayer()

    # Initialisation de la grille de jeu pour deux joueurs
    image_path2 = "picture/imageMultiplayer.png"
    image = InterfaceMultiplayer.show_grid(image_path2)
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return

    # Initialisation des joueurs
    player1 = Player(score=0, life=3)
    player2 = Player(score=0, life=3)

    # Affichage des vies initiales
    image = InterfaceMultiplayer.show_life(image, player1.life)
    image = InterfaceMultiplayer.show_life2(image, player2.life)

    # Affichage des scores initiaux
    InterfaceMultiplayer.show_score(player1.score, player1.name, image)
    InterfaceMultiplayer.show_score2(player2.score, player2.name, image)

    # Initialisation des taupes et du timer
    mole_grid1 = MoleGrid()
    mole_grid2 = MoleGrid()
    timer = Timer()
    camera = Camera()
    time_sleep = max(player1.time_sleep,player2.time_sleep)

    # Boucle de jeu principale
    num_manches = 5
    current_manche = 0

    #effet sonore
    # Démarrer la musique de fond
    background_thread = threading.Thread(target=Audio.play_background_music)
    background_thread.daemon = True
    background_thread.start()


    while current_manche < num_manches and player1.life > 0 and player2.life > 0:
        # Démarrage du chronomètre (que au premier tour)
        if current_manche == 0:
            timer.startlimit()

        # Sélectionner une taupe pour chaque joueur (indices de 0 à 2)
        mole_index_player1 = mole_grid1.randomAppear()
        mole_index_player2 = mole_grid2.randomAppear()

        mole_grid1.nb_mole += 1
        mole_grid2.nb_mole += 1

        # Afficher les taupes
        image = InterfaceMultiplayer.show_mole(image, mole_index_player1)
        image = InterfaceMultiplayer.show_mole2(image, mole_index_player2)


        # Variables pour gérer les priorités
        winner_detected = False
        first_player_to_tap = None

        # Démarrage des timers pour chaque joueur
        start_time_player1 = time.time()
        start_time_player2 = time.time()
        aruco_detected = False


        while time.time() - start_time_player1 < time_sleep and time.time()-start_time_player2 < time_sleep and not aruco_detected:
            cv2.imshow("Game Base", image)
            if cv2.waitKey(1) & 0xFF == ord('q'): 
               break

            ret, frame = camera.captureImg()
            if not ret:
                print("Error capturing image.")
                continue

            is_aruco_detected, marker_corners, marker_ids = camera.detectAruco(frame)
            detected_ids = marker_ids.flatten() if marker_ids is not None else []

            # Vérifier si player1 tape
            if not winner_detected:
                hidden_id1, position1 = grid_player1.is_one_aruco_hidden()
                if hidden_id1 is not None:
                    winner_detected = True
                    first_player_to_tap = 1
                    if player1.tapMole(camera, grid_player1, mole_grid1.position_mole):
                        reaction_time1 = player1.record_reaction_time(start_time_player1)
                        image = InterfaceMultiplayer.show_hammer(image, mole_grid1.position_mole)
                        #ajout effet sonore comme joueur ayant tapé la taupe
                        Audio.audiomole()

                        image = InterfaceMultiplayer.show_mole_dead(image, mole_grid1.position_mole)
                        timer.updateTimes()
                        cv2.imshow("Game Base", image)
                        cv2.waitKey(1000)
                        image = remove_mole(image, mole_grid1.position_mole, player1, player2)
                    else:
                        image = InterfaceMultiplayer.show_hammer(image, position1)
                        #ajout effet sonore comme joueur ayant tapé la taupe
                        Audio.audiomole()

                        cv2.imshow("Game Base", image)
                        cv2.waitKey(1000)
                        image = remove_dead_mole(image, mole_grid1.position_mole, player1,player2)


            # Vérifier si player2 tape
            if not winner_detected:
                hidden_id2, position2 = grid_player2.is_one_aruco_hidden()
                if hidden_id2 is not None:
                    winner_detected = True
                    first_player_to_tap = 2
                    if player2.tapMole(camera, grid_player2, mole_grid2.position_mole):
                        reaction_time2 = player2.record_reaction_time(start_time_player2)
                        image = InterfaceMultiplayer.show_hammer2(image, mole_grid2.position_mole)
                        #ajout effet sonore comme joueur ayant tapé la taupe
                        Audio.audiomole()

                        image = InterfaceMultiplayer.show_mole_dead2(image, mole_grid2.position_mole)
                        timer.updateTimes()
                        cv2.imshow("Game Base", image)
                        cv2.waitKey(1000)
                        image = remove_mole(image, mole_grid2.position_mole, player1, player2)
                    else:
                        image = InterfaceMultiplayer.show_hammer2(image, position2)
                        #ajout effet sonore comme joueur ayant tapé la taupe
                        Audio.audiomole()

                        cv2.imshow("Game Base", image)
                        cv2.waitKey(1000)
                        image = remove_dead_mole(image, mole_grid2.position_mole, player1, player2)

        # Nettoyage après le tour
        if not winner_detected:
            print("Aucun ArUco détecté pendant les 10 secondes.")
            cv2.imshow("Game Base", image)
            cv2.waitKey(1000)
            image = remove_mole(image, mole_grid1.position_mole, player1, player2)
            image = remove_mole(image, mole_grid2.position_mole, player1, player2)


        # Incrémentation du nombre de manches
        current_manche += 1


    # Affichage des résultats finaux
    if player1.life <= 0 or player2.life <= 0:
        image_path = "picture/fondVert.png"
        image = cv2.imread(image_path)
        image = InterfaceMultiplayer.show_loser(image)

    image_path = "picture/statMultiplayer.png"
    image = cv2.imread(image_path)

    # Calcul des statistiques pour chaque joueur
    reussite1 = player1.calculateStatPercentageSuccessPlayer(mole_grid1.nb_mole)
    reussite2 = player2.calculateStatPercentageSuccessPlayer(mole_grid2.nb_mole)
    vitesseMoy1 = player1.calculateStatAveragePlayerSpeed()
    vitesseMoy2 = player2.calculateStatAveragePlayerSpeed()

    # Affichage des statistiques
    image = InterfaceMultiplayer.show_stat(image, player1.name, player1.score, player1.nb_taupe_tapee, reussite1, vitesseMoy1, player2.name, player2.score, player2.nb_taupe_tapee, reussite2, vitesseMoy2)
    
    # Affichage du finish 
    image_path = "picture/fondVert.png"
    image = cv2.imread(image_path)
    image = InterfaceMultiplayer.show_finish(image)

    #fin effet sonores
    Audio.stop_background_music()

    cv2.imshow("Game Base", image)
    cv2.waitKey(0)  
    camera.release()
    cv2.destroyAllWindows()


# Appel de la fonction principale
if __name__ == "__main__":
    main()