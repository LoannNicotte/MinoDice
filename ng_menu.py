import pygame
import assets as ass
import game
import fonctions_annexes as fa
import sys

class Ng_menu():

    def __init__(self, player):
        #pygame data
        self.screen = ass.screen
        self.clock = pygame.time.Clock()
        self.player = player
        self.run = True

        #rect
        self.rect_menu = pygame.Rect(ass.convert(1248),ass.convert(581),ass.convert(317),ass.convert(315))
        self.rect_back = pygame.Rect(ass.convert(1595),ass.convert(937),ass.convert(278),ass.convert(96))
        self.rect_pseudo = pygame.Rect(ass.convert(572),ass.convert(352),ass.convert(198),ass.convert(76))
        self.rect_name = pygame.Rect(ass.convert(1148),ass.convert(414),ass.convert(198),ass.convert(76))
        self.rect_password = pygame.Rect(ass.convert(859),ass.convert(824),ass.convert(198),ass.convert(76))
        self.rect_private = pygame.Rect(ass.convert(459),ass.convert(746),ass.convert(100),ass.convert(100))

        #entry data
        self.entry_selected = None
        self.pseudo = ""
        self.name = ""
        self.password = ""
        self.private = False
        self.pseudo_render = ass.runewood_40.render("", True, (255, 255, 255))
        self.name_render = ass.runewood_40.render("", True, (255, 255, 255))
        self.password_render = ass.runewood_40.render("", True, (255, 255, 255))

        self.key_pressed = {}

    def display(self):
        self.screen.blit(ass.NG_background, (0,0))

        pos = pygame.mouse.get_pos()


        #Password display
        if self.private:
            self.screen.blit(ass.NG_password, (ass.convert(801),ass.convert(581)))

        #Private button
        if self.rect_private.collidepoint(pos):
            self.screen.blit(ass.NG_private_on, (ass.convert(453),ass.convert(740)))
        elif self.private:
            self.screen.blit(ass.NG_private_select, (ass.convert(453),ass.convert(740)))
        else:
            self.screen.blit(ass.NG_private_off, (ass.convert(453),ass.convert(740)))

        #Back button
        if self.rect_back.collidepoint(pos):
            self.screen.blit(ass.NG_back_on, (ass.convert(1595),ass.convert(937)))
            if pygame.mouse.get_pressed()[0]:
                return "BACK"
        else:
            self.screen.blit(ass.NG_back_off, (ass.convert(1595),ass.convert(937)))

        #New Game button
        if self.valid_entry():
            if self.rect_menu.collidepoint(pos):
                self.screen.blit(ass.NG_menu_on, (ass.convert(1248),ass.convert(581)))
                if pygame.mouse.get_pressed()[0]:
                    return "PLAY"
            else:
                self.screen.blit(ass.NG_menu_off, (ass.convert(1248),ass.convert(581)))
        else:
            self.screen.blit(ass.NG_menu_lock, (ass.convert(1248),ass.convert(581)))

        self.display_txt()

    def display_txt(self):

        for i, (rect, txt) in enumerate([(self.rect_pseudo, self.pseudo_render),
                                         (self.rect_name, self.name_render),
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
            self.screen.blit(txt, (rect.centerx - txt.get_width()//2, rect.top + ass.convert(15)))

    def enter_key(self, key):
        entry = [self.pseudo, self.name, self.password]
        rect = [self.rect_pseudo, self.rect_name, self.rect_password]
        render = [self.pseudo_render, self.name_render, self.password_render]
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


        self.pseudo, self.name, self.password = entry
        self.render_update()

    def render_update(self):
        self.pseudo_render = ass.runewood_40.render(self.pseudo, True, (255, 255, 255))
        self.name_render = ass.runewood_40.render(self.name, True, (255, 255, 255))
        self.password_render = ass.runewood_40.render(self.password, True, (255, 255, 255))

    def valid_entry(self):
        return self.pseudo != "" and self.name != "" and (not self.private or self.password != "")

    def update(self):
        pos = pygame.mouse.get_pos()
        #cursor modification
        if (self.rect_menu.collidepoint(pos) and self.valid_entry()) or self.rect_back.collidepoint(pos) or self.rect_private.collidepoint(pos):
            if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_HAND:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        elif self.rect_pseudo.collidepoint(pos) or self.rect_name.collidepoint(pos) or (self.rect_password.collidepoint(pos) and self.private):
            if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_IBEAM:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_IBEAM)
        else:
            if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_ARROW:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

        #pressed key
        time = pygame.time.get_ticks()
        for key, (time1, time2) in self.key_pressed.items():
            if (len(pygame.key.name(key)) == 1 or key == pygame.K_BACKSPACE) and time - time1 > 500 and time - time2 > 50:
                self.enter_key(pygame.key.name(key))
                self.key_pressed[key] = (time1, time)



        #text update
        self.render_update()

        pygame.display.update()

    def create_game(self):
        self.player.pseudo = self.pseudo
        partie = game.Game(self.player, self.name, self.private, self.password)
        partie.add_player(self.player.id, self.player.pseudo, "", True)
        fa.send_msg(self.player.client, ["add_game", partie.to_Json()])
        partie.launch()
        partie.supr_player(self.player.id)
        del partie
        self.run = False

    def launch(self):
        while self.run:
            try:
                self.clock.tick(30)

                result = self.display()
                self.update()

                for event in pygame.event.get():

                    if event.type == pygame.KEYDOWN:
                        self.key_pressed[event.key] = (pygame.time.get_ticks(),pygame.time.get_ticks())
                        if event.key == pygame.K_ESCAPE:
                            self.run = False

                        elif self.entry_selected:
                            self.enter_key(pygame.key.name(event.key))

                    elif event.type == pygame.KEYUP:
                        del self.key_pressed[event.key]

                    elif event.type == pygame.MOUSEBUTTONUP:
                        pos = pygame.mouse.get_pos()

                        if self.rect_pseudo.collidepoint(pos):
                            self.entry_selected = 1
                        elif self.rect_name.collidepoint(pos):
                            self.entry_selected = 2
                        elif self.rect_password.collidepoint(pos) and self.private:
                            self.entry_selected = 3
                        elif self.rect_private.collidepoint(pos):
                            self.private = not self.private
                            if self.private == False:
                                self.entry_selected = None
                                self.password = ""
                        else:
                            self.entry_selected = None

                if result == "BACK":
                    self.run = False

                elif result == "PLAY":
                    self.create_game()

            except KeyboardInterrupt:
                sys.exit()
