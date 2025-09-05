import pygame
import assets as ass

class Bag_animation:

    def __init__(self, screen):
        self.screen = screen

        self.state = 0
        self.rect_bag = pygame.Rect(ass.convert(1518),ass.convert(820),ass.convert(192),ass.convert(213))

        self.index_frame = 0
        self.last_increment = 0
        self.index_limit = 21

        self.freq = 50 #ms


    def display(self):
        if self.state == 0:
            bag = ass.BA_bag_scale_up[self.index_frame]
            self.screen.blit(bag, (ass.convert(1614)  - bag.get_width() / 2, ass.convert(926) - bag.get_height() / 2))

        elif self.state == 1:
            bag = ass.BA_bag_rotation[self.index_frame]
            self.screen.blit(bag, (ass.convert(1760)  - bag.get_width() / 2, ass.convert(926) - bag.get_height() / 2))

        elif self.state == 2:
            bag = ass.BA_bag_rotation[6]
            self.screen.blit(bag, (ass.convert(1760)  - bag.get_width() / 2, ass.convert(926) - bag.get_height() / 2))
            self.screen.blit(ass.BA_background_shadow, (0, 0))
            halo = ass.BA_light_halo_rotations[self.index_frame]
            self.screen.blit(halo, halo.get_rect(center = (ass.convert(1920/2), ass.convert(1080/2))))

    def update(self):
        time = pygame.time.get_ticks()
        if time - self.last_increment >= self.freq:
            if self.index_frame == self.index_limit:
                self.index_frame = 0
            else:
                self.index_frame += 1

            self.last_increment = time



    def next_state(self):
        self.state += 1
        self.last_increment = pygame.time.get_ticks()
        if self.state == 1:
            self.index_frame = 6
            self.freq = 20
            self.index_limit = 21
        elif self.state == 2:
            self.index_frame = 0
            self.freq == 20
            self.index_limit = 119
