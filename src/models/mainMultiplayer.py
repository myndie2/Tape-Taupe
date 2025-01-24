import cv2
from camera import Camera
from playerGrid import GridPlayer
from moleGrid import MoleGrid
from interfaceMultiplayer import InterfaceMultiplayer
from player import Player
from timer import Timer
import time

# Mettre à jour l'affichage pour faire apparaitre une taupe vivante
def remove_mole(image, mole_position, player):
    image_path = "imageSolo.png"
    image = InterfaceMultiplayer.show_grid(image_path)
    # Afficher les vies et le score
    image = InterfaceMultiplayer.show_life(image, player.life)
    InterfaceMultiplayer.show_score(player.score, image)
    return image

# Mettre à jour l'affichage pour faire apparaitre une taupe morte 
def remove_dead_mole(image, mole_position, player):
    image_path = "imageSolo.png"
    image = InterfaceMultiplayer.show_grid(image_path)
    # Afficher les vies et le score
    image = InterfaceMultiplayer.show_life(image, player.life)
    InterfaceMultiplayer.show_score(player.score, image)
    return image

def main():
    image_path = "fondVert.png"
    image = cv2.imread(image_path)
    if image is None:
        print("Erreur : Impossible de charger l'image de fond.")
        return

    # Affichage du message de bienvenue
    image = InterfaceMultiplayer.welcome(image)

    # Initialisation de la grille de jeu pour deux joueurs
    image_path2 = "imageMultiplayer.png"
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
    InterfaceMultiplayer.show_score(player1.score, image)
    InterfaceMultiplayer.show_score2(player2.score, image)

    # Initialisation des taupes et du timer
    mole_grid = MoleGrid()
    timer = Timer()

    # Boucle de jeu principale
    num_manches = 5
    current_manche = 0

    while current_manche < num_manches and player1.life > 0 and player2.life > 0:
        current_manche += 1
        print(f"Manche {current_manche}/{num_manches}")

        # Sélectionner une taupe pour chaque joueur (indices de 0 à 2)
        mole_index_player1 = mole_grid.spawn_mole()
        mole_index_player2 = mole_grid.spawn_mole()

        # Afficher les taupes
        image = InterfaceMultiplayer.show_mole(image, mole_index_player1)
        image = InterfaceMultiplayer.show_mole2(image, mole_index_player2)

        cv2.imshow("Game Base", image)

        # Simulation d'attente pour les joueurs
        timer.start()
        player1_action = camera.detect_action(player=1)  # Détection d'action pour le joueur 1
        player2_action = camera.detect_action(player=2)  # Détection d'action pour le joueur 2
        elapsed_time = timer.stop()

        # Mise à jour des scores et vies pour chaque joueur
        if player1_action == mole_index_player1:
            player1.score += 10
            image = InterfaceMultiplayer.show_mole_dead(image, mole_index_player1)
        else:
            player1.life -= 1

        if player2_action == mole_index_player2:
            player2.score += 10
            image = InterfaceMultiplayer.show_mole_dead2(image, mole_index_player2)
        else:
            player2.life -= 1

        # Réafficher les vies et scores mis à jour
        image = InterfaceMultiplayer.show_life(image, player1.life)
        image = InterfaceMultiplayer.show_life2(image, player2.life)
        InterfaceMultiplayer.show_score(player1.score, image)
        InterfaceMultiplayer.show_score2(player2.score, image)

        cv2.imshow("Game Base", image)

        # Attendre un court instant avant la manche suivante
        if cv2.waitKey(2000) & 0xFF == ord('q'):
            break

    # Affichage des résultats finaux
    if player1.life <= 0 or player2.life <= 0:
        image = InterfaceMultiplayer.show_loser(image)
    else:
        image = InterfaceMultiplayer.show_finish(image)

    # Affichage du score final pour les deux joueurs
    print(f"Score final : Joueur 1 - {player1.score}, Joueur 2 - {player2.score}")

    cv2.destroyAllWindows()


# Appel de la fonction principale
if __name__ == "__main__":
    main()