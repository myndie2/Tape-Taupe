from camera import Camera
from moleGrid import MoleGrid
# from multiPlayer import MultiPlayer
from player import Player
from playerGrid import GridPlayer
from timer import Timer
from interface import Interface
import time
import cv2
import numpy as np



def main():
    # Initialisation
    player = Player(score= 0, life= 3)
    gridplayer = GridPlayer()
    moleGrid = MoleGrid()
    timer = Timer()
    camera = Camera()

    # Affichage de bienvenue dans le jeu puis afficahge de l'interafce avec la grille
    def welcome_main() :
        while timer.start_time == None :
            welcome = self.interface.welcome()
            time.sleep(3)
            show_grid = self.interface.show_grid()

    # Lancer le chronomètre dès qu'une taupe apparait 
    def play() : 
        timer.startlimit()
        moleGrid.updateGrid()
        while timer.current_mole_time != 120 or player.life != 0:
            while moleGrid.toBeTap() or player.lifeLess() : 
                moleGrid.updateGrid()
                gridplayer.run()
                if gridplayer.is_one_aruco_hidden()==True and gridplayer.position== moleGrid.position_mole:
                    interface.show_hammer(position: moleGrid.position_mole)
                    timer.sleep(3)
                    player.addPoints()
                    interface.show_score(score: player.score)
                    interface.show_mole_dead(position: moleGrid.position_mole)
                    timer.sleep(3)
                    moleGrid.toBeTap()
                elif gridplayer.is_one_aruco_hidden()==True and gridplayer.position!= moleGrid.position_mole:
                    interface.show_hammer(position: gridplayer.position)
                    timer.sleep(3)
                    interface.show_life(nblife: player.life)
                    timer.sleep(3)
                    player.lifeLess()
                else : 
                    interface.show_life(nblife: player.life)
                    timer.sleep(3)
                    player.lifeLess()

    if player.life == 0 :
        interface.show_loser()
        time.sleep(3)
    else : 
        interface.show_finish()
        time.sleep(3)
    player.calculateStatAveragePlayerSpeed()
    player.calculateStatPercentageSuccessPlayer()
    interface.show_stats()

        

                











