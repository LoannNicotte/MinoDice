import pygame
import assets as ass
import random
import fonctions_annexes as fa
import threading
import sys
import socket
import bag_animation

class Game:

    def __init__(self, player, name="", private="", password=""):
        #pygame data
        self.screen = ass.screen
        self.clock = pygame.time.Clock()
        self.run = True

        self.client = player.client
        self.player = player

        self.id = self.get_id()
        self.name = name
        self.private = private
        self.password = password

        self.nb_players = 0
        self.players = []
        self.pseudo_render = []
        self.avatars = ["griffon", "jack_lantern", "minautore", "momie", "sirene", "skeleton"]

        self.state = "waiting_players"
        self.start_time = 0

        self.add_player_wait = False

        self.animations = {"bag" : bag_animation.Bag_animation(self.screen)}

    def get_id(self):
        fa.send_msg(self.client, ["get_new_game_id", None])
        _, id = fa.recv_msg(self.client)
        return id

    def get_index_player(self, player_id):
        for i, (id, pseudo ,avatar) in enumerate(self.players):
            if id == player_id:
                return i

    def add_player(self, id, pseudo, avatar, original):
        self.nb_players += 1
        if avatar == "":
            avatar = random.choice(self.avatars)

        self.avatars.remove(avatar)
        if original:
            self.pseudo_render.insert(0, ass.runewood_25.render(pseudo, True, (255, 255, 255)))
            self.players.insert(0, (id, pseudo, avatar))

        else:
            self.pseudo_render.append(ass.runewood_25.render(pseudo, True, (255, 255, 255)))
            self.players.append((id, pseudo, avatar))


    def get_player_data(self, player_id):
        for id, pseudo ,avatar in self.players:
            if id == player_id:
                return (id, pseudo, avatar)

    def supr_player(self, player_id):
        self.nb_players -= 1
        self.avatars.append(self.get_player_data(player_id)[2])
        self.pseudo_render.pop(self.get_index_player(player_id))
        self.players.pop(self.get_index_player(player_id))


    def display(self):
        self.screen.blit(ass.G_background, (0,0))
        self.display_player()

        if self.state == "waiting_players":
            self.display_wainting_players()

        elif self.state == "starting":
            self.display_starting()

        elif self.state == "begin":
            self.animations["bag"].display()

    def display_player(self):
        if not self.add_player_wait:
            self.screen.blit(ass.G_avatar[self.players[0][2]], (ass.convert(869),ass.convert(889)))
            self.screen.blit(self.pseudo_render[0], (ass.convert(969) - self.pseudo_render[0].get_width()/2,
                                                     ass.convert(891) - self.pseudo_render[0].get_height()/2))

            for i in range(1,self.nb_players):
                self.screen.blit(ass.G_template, ass.G_pos[self.nb_players][i-1][0])
                self.screen.blit(ass.G_avatar[self.players[i][2]], ass.G_pos[self.nb_players][i-1][0])
                pos_txt = (ass.G_pos[self.nb_players][i-1][1][0] - self.pseudo_render[i].get_width()/2,
                       ass.G_pos[self.nb_players][i-1][1][1] - self.pseudo_render[i].get_height()/2)
                self.screen.blit(self.pseudo_render[i], pos_txt)

    def display_wainting_players(self):
        time = pygame.time.get_ticks()
        self.screen.blit(ass.G_waiting_for_players[(time // 500) % 3], (ass.convert(581), ass.convert(489)))

        if self.nb_players >= 3:
            if ass.G_rect_click_to_play.collidepoint(pygame.mouse.get_pos()):
                self.screen.blit(ass.G_click_to_play_on, (ass.convert(1417),ass.convert(858)))
            else:
                self.screen.blit(ass.G_click_to_play_off, (ass.convert(1417),ass.convert(858)))

    def display_starting(self):
        time = pygame.time.get_ticks()
        delta_t = (time - self.start_time)//1000
        if delta_t < 4:
            self.screen.blit(ass.G_starting[delta_t], (ass.convert(741),ass.convert(414)))


    def update(self):
        pos = pygame.mouse.get_pos()
        if self.state == "waiting_game" and self.nb_players >= 3 and ass.G_rect_click_to_play.collidepoint(pos):
            if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_HAND:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)

        elif not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_ARROW:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

        if self.state == "starting":
            if (pygame.time.get_ticks() - self.start_time)//1000 > 3.9:
                self.next_turn()

        elif self.state == "begin":
            self.animations["bag"].update()

        pygame.display.update()

    def recv_communication(self):
        while self.run:
            try:
                recv = fa.recv_msg(self.client)
                print(recv)
                if recv:
                    cmd, data = recv
                    if cmd == "add_player":
                        (id, pseudo, avatar) = data
                        self.add_player(id, pseudo, avatar, False)

                    if cmd == "supr_player":
                        #data = player id
                        self.supr_player(int(data))

                    if cmd == "get_game":
                        fa.send_msg(self.client, ["game", self.to_Json()])

                    if cmd == "start_game":
                        #data = player id qui commence a jouer
                        self.start_game(int(data))

            except socket.timeout:
                # pas de donnée pendant 1 s → on recommence la boucle
                continue


            except Exception as e:
                print(f"Erreur communication : {e}")
                break

    def start_game(self, id):
        self.state = "starting"
        self.start_time = pygame.time.get_ticks()
        if id == self.player.id:
            fa.send_msg(self.client, ["start_game", (self.player.id, self.id)])

    def next_turn(self):
        self.state = "begin"

    def leave_game(self):
        if self.nb_players > 1:
            fa.send_msg(self.client, ["supr_player_in_game", (self.get_player_data(self.players[0][0]), self.id)])
        else:
            fa.send_msg(self.client, ["supr_game", self.id])




    def launch(self):
        self.client.settimeout(0.5)
        threading.Thread(target=self.recv_communication, daemon=True).start()

        while self.run:
            try:
                self.clock.tick(30)

                self.display()
                self.update()

                for event in pygame.event.get():

                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            self.run = False

                    elif event.type == pygame.MOUSEBUTTONUP:
                        pos = pygame.mouse.get_pos()
                        if self.state == "waiting_players" and self.nb_players >= 3:
                            if ass.G_rect_click_to_play.collidepoint(pos):
                                self.start_game(self.player.id)

                        elif self.state == "begin":
                            if self.animations["bag"].rect_bag.collidepoint(pos):
                                self.animations["bag"].next_state()


            except EOFError:
                sys.exit()

            except KeyboardInterrupt:
                sys.exit()

        self.client.settimeout(None)
        self.leave_game()


    def to_Json(self):
        return({
                "id": self.id,
                "name": self.name,
                "private": self.private,
                "password": self.password,
                "nb_players": self.nb_players,
                "players": self.players,
                "avatars": self.avatars,
                "state": self.state,
                })

    def from_Json(self, game_json):
        self.id = game_json["id"]
        self.name = game_json["name"]
        self.private = game_json["private"]
        self.password = game_json["password"]
        self.nb_players = game_json["nb_players"]
        self.players = game_json["players"]
        self.avatars = game_json["avatars"]
        self.state = game_json["state"]

        for _, pseudo , _ in self.players:
            self.pseudo_render.append(ass.runewood_25.render(pseudo, True, (255, 255, 255)))
