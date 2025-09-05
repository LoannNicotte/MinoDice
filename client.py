"""
ssh ubuntu@51.75.162.176

scp serveur.py ubuntu@51.75.162.176:~/mino_dice/

Wifi: 192.168.1.77
"""

import pygame
import socket
import main_menu
import player
import fonctions_annexes as fa


def connect():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("192.168.1.77", 5555))  # ← Remplace par IP réelle (ex: "192.168.1.42")
    return client

def main():
    client = connect()
    msg , player_id = fa.recv_msg(client)  # reçoit ID
    print("player", player_id, "connecté")
    joueur = player.Player(player_id, client)

    mm = main_menu.main_menu(joueur)
    pygame.display.set_caption("Mino Dice")

    mm.launch()


if __name__ == "__main__":
    main()
