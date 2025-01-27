import cv2
from camera import Camera
from playerGrid import GridPlayer
from moleGrid import MoleGrid
from interface import Interface
from player import Player
from timer import Timer
from audio import Audio
import time
import threading
from requests import post
import json

BASE_URL = "http://172.19.218.83:3000"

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

def api_post(path, payload):
    try:
        url = f"{BASE_URL}{path}"
        response= post(url, json=payload)
        return response.json()
    except Exception as e:
        print(f"Error: {e}")
        return None

def send_game_data(player, mole_grid):
    playload = {
        "score": player.score,
        "lives": player.life,
        "nb_mole" : mole_grid.nb_mole,
        "success_rate" : player.calculateStatPercentageSuccessPlayer(mole_grid.nb_mole),
        "average_speed" : player.calculateStatAveragePlayerSpeed()
    }
    return api_post("/dweet/for/un-nom-original",playload)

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

    #effet sonore
    # Démarrer la musique de fond
    background_thread = threading.Thread(target=Audio.play_background_music)
    background_thread.daemon = True
    background_thread.start()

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
                #ajout effet sonore comme joueur ayant tapé la taupe
                Audio.audiomole()
                image = Interface.show_mole_dead(image, mole_grid.position_mole)
                timer.updateTimes()
                cv2.imshow("Game Base", image)
                cv2.waitKey(1000)
                image = remove_mole(image, mole_grid.position_mole, player)
            else:
                # Mauvaise taupe tapée
                image = Interface.show_hammer(image, position)
                #ajout effet sonore comme joueur ayant tapé la taupe
                Audio.audiomole()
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
        send_game_data(player, mole_grid)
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

    #Envoi des statistiques finales
    send_game_data(player, mole_grid)

    # #fin effet sonores
    Audio.stop_background_music()

    cv2.imshow("Game Base", image)
    cv2.waitKey(0)  
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()