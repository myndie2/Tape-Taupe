from moleGrid import MoleGrid
from player import Player
from playerGrid import GridPlayer
from timer import Timer
from interface import Interface
import time
import cv2
# from multiPlayer import MultiPlayer



def main():
    image_path = "fondVert.png"  # Chemin vers l'image de fond de bienvenue
    image = cv2.imread(image_path)  # Charger l'image de fond

    # Initialisation
    player = Player(score= 0, life= 3)
    gridplayer = GridPlayer()
    moleGrid = MoleGrid()
    timer = Timer()


    # Affichage de bienvenue dans le jeu puis afficahge de l'interafce avec la grille
    while timer.start_time == None :
        if image is None:
            print("Erreur : Impossible de charger l'image de fond.")
        else:
            # Afficher l'écran de bienvenue
            image = Interface.welcome(image)
            # Charger l'image de jeu de base
            image_path2 = "imageSolo.png"  # Chemin vers l'image de fond de jeu
            image = Interface.show_grid(image_path2)


        # Lancer le chronomètre dès qu'une taupe apparait  
        timer.startlimit()
        moleGrid.updateGrid()
        while timer.current_mole_time != 120 or player.life != 0:
            while moleGrid.toBeTap() or player.lifeLess()==None : 
                moleGrid.updateGrid()
                gridplayer.run()
                if gridplayer.is_one_aruco_hidden()==True and gridplayer.position== moleGrid.position_mole:
                    Interface.show_hammer(image, moleGrid.position_mole)
                    timer.sleep(3)
                    player.addPoints()
                    Interface.show_score(player.score, image)
                    Interface.show_mole_dead(image, moleGrid.position_mole)
                    timer.sleep(3)
                    moleGrid.toBeTap()
                elif gridplayer.is_one_aruco_hidden()==True and gridplayer.position!= moleGrid.position_mole:
                    Interface.show_hammer(image, gridplayer.position)
                    timer.sleep(3)
                    Interface.show_life(image, player.life)
                    timer.sleep(3)
                    player.lifeLess()
                else : 
                    Interface.show_life(image,player.life)
                    timer.sleep(3)
                    player.lifeLess()

        if player.life == 0 :
            Interface.show_loser()
            time.sleep(3)
        else : 
            Interface.show_finish()
            time.sleep(3)
        player.calculateStatAveragePlayerSpeed()
        player.calculateStatPercentageSuccessPlayer()
        Interface.show_stats()

if __name__ == "__main__":
    main()

# if __name__ == "__main__":
#     # Charger l'image de base et l'écran de bienvenue
#     image_path = "fondVert.png"  # Chemin vers l'image de fond de bienvenue
#     image = cv2.imread(image_path)  # Charger l'image de fond
#
#     if image is None:
#         print("Erreur : Impossible de charger l'image de fond.")
#     else:
#         # Afficher l'écran de bienvenue
#         image = welcome(image)
#
#         # Charger l'image de jeu de base
#         image_path2 = "imageSolo.png"  # Chemin vers l'image de fond de jeu
#         image = display_base_image(image_path2)
#
#         if image is None:
#             print("Erreur : Impossible de charger l'image de fond.")
#         else:
#             # Mettre à jour les vies et la taupe
#             lives_count = 3  # Modifiez cette valeur pour tester (1, 2 ou 3)
#             image = show_life(image, lives_count)
#             image = show_mole(image, 1)
#             image = show_mole_dead(image, 2)
#             image = show_hammer(image, 2)
#
#             image = show_score(100, image)
#
#             image_path3 = "fondVert.png"  # Chemin vers l'image de fond de bienvenue
#             image = cv2.imread(image_path3)  # Charger l'image de fond
#             image = show_loser(image)
#
#             # Afficher la fenêtre mise à jour (elle reste ouverte jusqu

                











