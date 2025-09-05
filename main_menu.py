import pygame
import assets as ass
import ng_menu
import jg_menu

class main_menu():

    def __init__(self, player):
        self.screen = ass.screen
        self.clock = pygame.time.Clock()
        self.player = player

        self.rect_ng = pygame.Rect(ass.convert(50 + 0),ass.convert(50 + 18),ass.convert(500),ass.convert(92))
        self.rect_jg = pygame.Rect(ass.convert(50 + 0),ass.convert(50 + 125),ass.convert(500),ass.convert(96))
        self.rect_r =  pygame.Rect(ass.convert(50 + 111),ass.convert(68 + 235),ass.convert(280),ass.convert(91))
        self.rect_e =  pygame.Rect(ass.convert(50 + 143),ass.convert(68 + 340),ass.convert(215),ass.convert(97))

    def display(self):
        self.screen.blit(ass.MM_background, (0,0))

        pos = pygame.mouse.get_pos()

        #cursor modification
        if self.rect_ng.collidepoint(pos) or self.rect_jg.collidepoint(pos) or self.rect_r.collidepoint(pos) or self.rect_e.collidepoint(pos):
            if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_HAND:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        else:
            if not pygame.mouse.get_cursor() == pygame.SYSTEM_CURSOR_ARROW:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

        #New Game button
        if self.rect_ng.collidepoint(pos):
            self.screen.blit(ass.MM_button_ng, (ass.convert(50),ass.convert(50)))

        #Join Game button
        elif self.rect_jg.collidepoint(pos):
            self.screen.blit(ass.MM_button_jg, (ass.convert(50),ass.convert(50)))

        #Rules button
        elif self.rect_r.collidepoint(pos):
            self.screen.blit(ass.MM_button_r, (ass.convert(50),ass.convert(50)))

        #Exit button
        elif self.rect_e.collidepoint(pos):
            self.screen.blit(ass.MM_button_e, (ass.convert(50),ass.convert(50)))


        else:
            self.screen.blit(ass.MM_button_off, (ass.convert(50),ass.convert(50)))



    def update(self):
        pygame.display.update()

    def launch(self):
        run = True
        result = ""
        while run:
            try:
                result = ""
                self.clock.tick(30)

                self.display()
                self.update()

                pos = pygame.mouse.get_pos()
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            run = False

                    if event.type == pygame.MOUSEBUTTONUP:
                        if self.rect_ng.collidepoint(pos):
                            result = "NEW GAME"
                        elif self.rect_jg.collidepoint(pos):
                            result = "JOIN GAME"
                        elif self.rect_r.collidepoint(pos):
                            result = "RULES"
                        elif self.rect_e.collidepoint(pos):
                            result = "EXIT"

                if result == "EXIT":
                    run = False

                elif result == "NEW GAME":
                    new_game = ng_menu.Ng_menu(self.player)
                    new_game.launch()
                    del new_game

                elif result == "JOIN GAME":
                    join_game = jg_menu.Jg_menu(self.player)
                    join_game.launch()
                    del join_game




            except EOFError:
                run = False

            except KeyboardInterrupt:
                run = False

        pygame.quit()
