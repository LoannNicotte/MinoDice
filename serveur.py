"""
ssh ubuntu@51.75.162.176

scp serveur.py ubuntu@51.75.162.176:~/mino_dice/

Wifi: 192.168.1.77
"""

import socket
import threading
import pickle
import struct

def send_msg(conn, obj):
    data   = pickle.dumps(obj, protocol=pickle.HIGHEST_PROTOCOL)
    length = struct.pack(">I", len(data))
    conn.sendall(length + data)

def recv_msg(conn):
    raw_len = conn.recv(4)
    if not raw_len:
        return None
    msg_len = struct.unpack(">I", raw_len)[0]
    buf = b""
    while len(buf) < msg_len:
        chunk = conn.recv(msg_len - len(buf))
        if not chunk:
            return None
        buf += chunk
    return pickle.loads(buf)

def get_game(games, id):
    for game in games:
        if game["id"] == id:
            return game
    return None

connections = {}   # mapping player_id → socket
games       = []   # list of game‐dicts, each must have an 'id' field

def generate_game_id():
    return max((g["id"] for g in games), default=0) + 1

def client_thread(conn, player_id):
    global player_count
    connections[player_id] = conn
    # Envoie un message de bienvenue avec l'ID du joueur
    send_msg(conn, ["welcome", player_id])

    try:
        while True:
            msg = recv_msg(conn)

            if not msg:
                break

            else:
                print("\nplayer:", player_id, msg)
                cmd, data = msg

                if cmd == "add_game":
                    # data = dict décrivant la partie
                    games.append(data)
                    print(f"game {data['id']} add")


                elif cmd == "supr_game":
                    game_id = data
                    games.remove(get_game(games, int(game_id)))
                    print(f"game {int(data)} supr")


                elif cmd == "get_new_game_id":
                    #data = None
                    new_id = generate_game_id()
                    send_msg(conn, ["new_game_id", new_id])
                    print("new id send")


                elif cmd == "get_games":
                    #data = None
                    send_msg(conn, ["games", games])
                    print("all games send")


                elif cmd == "get_game":
                    game_id = data
                    send_msg(conn, ["game", get_game(games, int(game_id))])
                    print(f"game {int(data)} send")


                elif cmd == "add_player_in_game":
                    [(id, pseudo, avatar), game_id] = data
                    game = get_game(games, int(game_id))

                    for player_id, _, _ in game["players"]:
                        send_msg(connections[player_id], ["add_player", (id, pseudo, avatar)])

                    game["players"].append((id, pseudo, avatar))
                    game["avatars"].remove(avatar)
                    game["nb_players"] += 1

                    print(f"player {pseudo} add in game {game_id}")


                elif cmd == "supr_player_in_game":
                    [(id, pseudo, avatar), game_id] = data
                    game = get_game(games, int(game_id))

                    game["players"].remove((id, pseudo, avatar))
                    game["avatars"].append(avatar)
                    game["nb_players"] -= 1

                    for player_id, _, _ in game["players"]:
                        send_msg(connections[player_id], ["supr_player", id])

                    print(f"player {pseudo} supr in game {game_id}")

                elif cmd == "start_game":
                    player_id, game_id = data
                    game = get_game(games, int(game_id))
                    game["state"] = "starting"

                    for id, _, _ in game["players"]:
                        if id != player_id:
                            send_msg(connections[id], ["start_game", player_id])


    except Exception as e:
        print(f"Erreur réseau pour client {player_id} : {e}")

    finally:
        conn.close()
        connections.pop(player_id, None)
        player_count -= 1
        print(f"Client {player_id} déconnecté")

def admin_console():
    global games
    while True:
        try:
            parts = input().split(" ")
            if parts[0] == "kick":
                player_id = int(parts[1])
                c = connections.get(player_id)
                if c:
                    try:
                        c.shutdown(socket.SHUT_RDWR)
                        c.close()
                        print(f"Joueur {player_id} expulsé.")
                    except Exception as e:
                        print(f"Erreur en kickant {player_id} : {e}")
                else:
                    print(f"Aucun joueur avec l’ID {player_id}")

            elif parts[0] == "reset_games":
                games = []
                print("games reset\n")

            elif parts[0] == "get_games":
                print(games)

        except KeyboardInterrupt:
            print("\n[🛑] Ctrl+C reçu. Arrêt du serveur...")
            break


# Setup du serveur
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 5555))
server.listen()
server.settimeout(1)
print("Serveur lancé sur le port 5555")

threading.Thread(target=admin_console, daemon=True).start()

player_count = 0
try:
    while True:
        try:
            conn, addr = server.accept()
            print(f"Joueur {player_count} connecté depuis {addr}")
            threading.Thread(target=client_thread, args=(conn, player_count), daemon=True).start()
            player_count += 1
        except socket.timeout:
            continue

except KeyboardInterrupt:
    print("\n[🛑] Ctrl+C reçu. Arrêt du serveur...")

finally:
    for c in list(connections.values()):
        try:
            c.shutdown(socket.SHUT_RDWR)
        except:
            pass
        c.close()
    server.close()
    print("Serveur fermé proprement.")
