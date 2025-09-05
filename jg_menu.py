import pygame
import assets as ass
import fonctions_annexes as fa
import game as ga

class Jg_menu():

    def __init__(self, player):
        #Pygame data
        self.screen = ass.screen
        self.clock = pygame.time.Clock()
        self.player = player
        self.run = True

        #Data
        self.games, self.rect_games = self.init_games()
        self.window = "games"
        self.game_select = None
        self.error = False

        #Rect
        self.rect_pseudo = pygame.Rect(ass.convert(851),ass.convert(377),ass.convert(198),ass.convert(76))
        self.rect_pseudo_password = pygame.Rect(ass.convert(572),ass.convert(352),ass.convert(198),ass.convert(76))
        self.rect_password = pygame.Rect(ass.convert(1148),ass.convert(414),ass.convert(198),ass.convert(76))
        self.rect_join = pygame.Rect(ass.convert(802),ass.convert(678),ass.convert(317),ass.convert(111))
        self.rect_back = pygame.Rect(ass.convert(1595),ass.convert(937),ass.convert(278),ass.convert(96))
        self.rect_close = pygame.Rect(ass.convert(1188),ass.convert(296),ass.convert(112),ass.convert(113))
        self.rect_refresh = pygame.Rect(ass.convert(1248),ass.convert(117),ass.convert(79),ass.convert(79))

        #entry data
        self.entry_selected = None
        self.pseudo = ""
        self.password = ""
        self.pseudo_render = ass.runewood_40.render("", True, (255, 255, 255))
        self.password_render = ass.runewood_40.render("", True, (255, 255, 255))
        self.key_pressed = {}

    def init_games(self):
        fa.send_msg(self.player.client,  ["get_games", None])
        _, games = fa.recv_msg(self.player.client)

        ret = []
        for game in games:
            if game["state"] == "waiting_players" and game["nb_players"] < 6:
                game_data = {"id": game["id"],

                             "name": game["name"],
                             "nb_players": game["nb_players"],
                             "private": game["private"],
                             "password": game["password"],
                             "id_surface": ass.runewood_50.render(str(game["id"]), True, (0, 0, 0)),
                             "name_surface": ass.runewood_50.render(game["name"], True, (0, 0, 0)),
                             "player_surface": ass.runewood_50.render(str(game["nb_players"]) + (" / 6"), True, (0, 0, 0))
                            }
                ret.append(game_data)

        rects = [pygame.Rect(ass.convert(637),ass.convert(272 + 55*i),ass.convert(644),ass.convert(50)) for i in range(len(ret))]

        return ret, rects
    def display(self):
        pos = pygame.mouse.get_pos()

        if self.window == "games":
            #Background
            self.screen.blit(ass.JG_background_games, (0,0))

            #Games hightlight:
            if not self.error:
                for rect in self.rect_games:
                    if rect.collidepoint(pos):
                        if pygame.mouse.get_pressed()[0]:
                            self.screen.blit(ass.JG_highlight_click, rect.topleft)
                        else:
                            self.screen.blit(ass.JG_highlight, rect.topleft)

            #Games
            self.display_games()

            #Refresh
            if self.rect_refresh.collidepoint(pos):
                self.screen.blit(ass.JG_refresh_on, (ass.convert(1248),ass.convert(117)))
            else:
                self.screen.blit(ass.JG_refresh_off, (ass.convert(1248),ass.convert(117)))

            #Error
            if self.error:
                self.screen.blit(ass.JG_join_lock, (ass.convert(802),ass.convert(678)))

                if self.error == "game_full":
                    self.screen.blit(ass.JG_error_game_full, (0, 0))
                elif self.error == "game_delete":
                    self.screen.blit(ass.JG_error_game_delete, (0, 0))
                elif self.error == "game_already_started":
                    self.screen.blit(ass.JG_error_game_already_started, (0, 0))

                if self.rect_close.collidepoint(pos):
                    self.screen.blit(ass.JG_close_on, (ass.convert(1188),ass.convert(296)))
                else:
                    self.screen.blit(ass.JG_close_off, (ass.convert(1188),ass.convert(296)))

            #Back
            if self.rect_back.collidepoint(pos):
                self.screen.blit(ass.NG_back_on, (ass.convert(1595),ass.convert(937)))
            else:
                self.screen.blit(ass.NG_back_off, (ass.convert(1595),ass.convert(937)))


        else:
            #Background
            if self.window == "join":
                self.screen.blit(ass.JG_background_join, (0,0))
            elif self.window == "join_password":
                self.screen.blit(ass.JG_background_join_password, (0,0))

            #Text
            self.display_txt()

            #close error
            if self.error:
                self.screen.blit(ass.JG_join_lock, (ass.convert(802),ass.convert(678)))

                if self.error == "incorrect_password":
                    self.screen.blit(ass.JG_error_incorrect_password, (0, 0))

                if self.rect_close.collidepoint(pos):
                    self.screen.blit(ass.JG_close_on, (ass.convert(1188),ass.convert(296)))
                else:
                    self.screen.blit(ass.JG_close_off, (ass.convert(1188),ass.convert(296)))

            else:
                #Join
                if not self.valid_entry():
                    self.screen.blit(ass.JG_join_lock, (ass.convert(802),ass.convert(678)))

                elif self.rect_join.collidepoint(pos):
                    self.screen.blit(ass.JG_join_on, (ass.convert(802),ass.convert(678)))
                else:
                    self.screen.blit(ass.JG_join_off, (ass.convert(802),ass.convert(678)))

            #Back
            if self.rect_back.collidepoint(pos):
                self.screen.blit(ass.NG_back_on, (ass.convert(1595),ass.convert(937)))
            else:
                self.screen.blit(ass.NG_back_off, (ass.convert(1595),ass.convert(937)))



    def valid_entry(self):
        return self.pseudo != "" and (not self.game_select["private"] or (self.game_select["private"] and  self.password != ""))


    def display_games(self):
        for i, game in enumerate(self.games):
            self.screen.blit(game["id_surface"], (ass.convert(661) - game["id_surface"].get_width() / 2,
                                                  ass.convert(275 + 55*i)))
            self.screen.blit(game["name_surface"], (ass.convert(854) - game["name_surface"].get_width() / 2,
                                                    ass.convert(272 + 55*i)))
            self.screen.blit(game["player_surface"], (ass.convert(1095) - game["player_surface"].get_width() / 2,
                                                      ass.convert(275 + 55*i)))
            if game["private"]:
                self.screen.blit(ass.JG_lock, (ass.convert(1213),ass.convert(282 + 55*i)))

    def display_txt(self):

        for i, (rect, txt) in enumerate([(self.rect_pseudo, self.pseudo_render),
                                         (self.rect_pseudo_password, self.pseudo_render),
                                         (self.rect_password, self.password_render)]):

            #cursor clignotant
            if i+1 == self.entry_selected and (pygame.time.get_ticks() // 500) % 2:

                pygame.draw.line(self.screen, (255, 255, 255),
                                 (rect.centerx + txt.get_width()/2 + ass.convert(2),
                                  rect.top + ass.convert(15)),
                                 (rect.centerx + txt.get_width()/2 + ass.convert(2),
                                  rect.bottom - ass.convert(25)),
                                 2)

            #affichage
            if self.window == "join" and i == 0:
                self.screen.blit(txt, (rect.centerx - txt.get_width()//2, rect.top + ass.convert(15)))
            elif self.window == "join_password" and i != 0:
                self.screen.blit(txt, (rect.centerx - txt.get_width()//2, rect.top + ass.convert(15)))


    def enter_key(self, key):
        entry = [self.pseudo, self.pseudo, self.password]
        rect = [self.rect_pseudo,self.rect_pseudo_password, self.rect_password]
        render = [self.pseudo_render, self.pseudo_render, self.password_render]
        txt = entry[self.entry_selected-1]

        keystate = pygame.key.get_pressed()
        capslock = pygame.key.get_mods() & pygame.KMOD_CAPS

        if key == "backspace" and len(txt):
            entry[self.entry_selected-1] = txt[:len(txt)-1]

        elif render[self.entry_selected-1].get_width() < rect[self.entry_selected-1].width - ass.convert(15):
            if key == "space" and len(txt):
                entry[self.entry_selected-1] += " "

            elif keystate[pygame.K_RSHIFT] or  keystate[pygame.K_LSHIFT] or capslock:
                if ass.K_maj.get(key):
                    entry[self.entry_selected-1] += ass.K_maj.get(key)
                elif key.isdigit():
                    entry[self.entry_selected-1] += key
                elif key.isalpha() and len(key) == 1:
                    entry[self.entry_selected-1] += key.upper()

            elif  keystate[pygame.K_RALT]:
                if ass.K_alt.get(key):
                    entry[self.entry_selected-1] += ass.K_alt.get(key)

            elif len(key) == 1:
                if key.isdigit():
                    entry[self.entry_selected-1] += ass.K_not_maj.get(key)
                else:
                    entry[self.entry_selected-1] += key

            elif len(key) == 3 and key[0] == "[" and key[2] == "]":
                entry[self.entry_selected-1] += key[1]


        if self.window == "join":
            self.pseudo = entry[0]
        elif self.window == "join_password":
            self.pseudo = entry[1]
            self.password = entry[2]

        self.render_update()

    def render_update(self):
        self.pseudo_render = ass.runewood_40.render(self.pseudo, True, (255, 255, 255))
        self.password_render = ass.runewood_40.render(self.password, True, (255, 255, 255))


    def reset_entry_data(self):
        self.entry_selected = None
        self.pseudo = ""
        self.password = ""
        self.render_update()
        self.error = False

    def update(self):
        pos = pygame.mouse.get_pos()

        #cursor modification
        if self.window == "games":

            on_game = False
            for rect in self.rect_games:
                on_game = on_game or rect.collidepoint(pos)

            if (on_game or self.rect_refresh.collidepoint(pos) or (self.error and self.rect_close.collidepoint(pos))) and not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_HAND:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)

            elif not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_ARROW:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)


        elif self.window == "join":
            if self.rect_pseudo.collidepoint(pos) or (self.rect_join.collidepoint(pos) and self.valid_entry()):
                if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_HAND:
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)

            elif not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_ARROW:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)


        elif self.window == "join_password":
            if not self.error:
                if self.rect_pseudo_password.collidepoint(pos) or self.rect_password.collidepoint(pos) or (self.rect_join.collidepoint(pos) and self.valid_entry()):
                    if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_HAND:
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)

                elif not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_ARROW:
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

            else:
                if self.rect_close.collidepoint(pos):
                    if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_HAND:
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)

                elif not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_ARROW:
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

        #pressed key
        time = pygame.time.get_ticks()
        if self.entry_selected:
            for key, (time1, time2) in self.key_pressed.items():
                if (len(pygame.key.name(key)) == 1 or key == pygame.K_BACKSPACE) and time - time1 > 500 and time - time2 > 50:
                    self.enter_key(pygame.key.name(key))
                    self.key_pressed[key] = (time1, time)

        pygame.display.update()

    def join_game(self):
        if self.window == "join" or ( self.window == "join_password" and self.password == self.game_select["password"]):

            fa.send_msg(self.player.client, ["get_game", int(self.game_select["id"])])
            cmd, data = fa.recv_msg(self.player.client)

            if data == None:
                self.error = "game_delete"
                self.games, self.rect_games = self.init_games()
                self.window = "games"

            elif data["state"] != "waiting_players":
                self.error = "game_already_started"
                self.games, self.rect_games = self.init_games()
                self.window = "games"

            elif int(data["nb_players"]) == 6:
                self.error = "game_full"
                self.games, self.rect_games = self.init_games()
                self.window = "games"

            else:
                self.player.pseudo = self.pseudo
                game = ga.Game(self.player)
                game.from_Json(data)
                game.add_player(self.player.id, self.player.pseudo, "", True)
                fa.send_msg(self.player.client, ["add_player_in_game", (game.get_player_data(self.player.id), self.game_select["id"])])
                game.launch()
                self.run = False

        elif self.window == "join_password" and self.password != self.game_select["password"]:

                self.error = "incorrect_password"
                self.password = ""
                self.render_update()


    def launch(self):
        while self.run:
            try:
                result = ""
                self.clock.tick(30)

                self.display()
                self.update()

                pos = pygame.mouse.get_pos()
                for event in pygame.event.get():

                    if event.type == pygame.KEYDOWN:
                        self.key_pressed[event.key] = (pygame.time.get_ticks(),pygame.time.get_ticks())
                        if event.key == pygame.K_ESCAPE:
                            self.run = False

                        elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                            if self.window != "game" and self.valid_entry():
                                self.join_game()

                        elif self.entry_selected:
                            self.enter_key(pygame.key.name(event.key))

                    elif event.type == pygame.KEYUP:
                        del self.key_pressed[event.key]

                    if event.type == pygame.MOUSEBUTTONUP:
                        if self.rect_back.collidepoint(pos):
                            result = "BACK"

                        if self.window == "games":
                            if self.error:
                                if self.rect_close.collidepoint(pos):
                                    self.error = False
                            else:
                                if self.rect_refresh.collidepoint(pos):
                                    self.games, self.rect_games = self.init_games()
                                else:
                                    for i, rect in enumerate(self.rect_games):
                                        if rect.collidepoint(pos):
                                            self.game_select = self.games[i]
                                            if self.games[i]["private"]:
                                                self.window = "join_password"
                                            else:
                                                self.window = "join"



                        else:
                            if self.error:
                                if self.rect_close.collidepoint(pos):
                                    self.error = False

                            else:
                                if self.window == "join":
                                    if self.rect_pseudo.collidepoint(pos):
                                        self.entry_selected = 1

                                    elif self.rect_join.collidepoint(pos):
                                        if self.valid_entry():
                                            self.join_game()


                                elif self.window == "join_password":
                                    if self.rect_pseudo_password.collidepoint(pos):
                                        self.entry_selected = 2

                                    elif self.rect_password.collidepoint(pos):
                                        self.entry_selected = 3

                                    elif self.rect_join.collidepoint(pos):
                                        if self.valid_entry():
                                            self.join_game()


                if result == "BACK":
                    if self.window == "games":
                        self.run = False
                    else:
                        self.window = "games"
                        self.reset_entry_data()


            except EOFError:
                self.run = False

            except KeyboardInterrupt:
                self.run = False
