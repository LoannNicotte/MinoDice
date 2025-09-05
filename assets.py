import pygame
pygame.init()

def convert(x):
    return round(x * screensize[0] / 1920)

def convert_pos(d):
    ret = {}
    for i in range(2,7):
        l = []
        for j in range(i-1):
            l.append(((convert(d[i][j][0][0]), convert(d[i][j][0][1])), (convert(d[i][j][1][0]), convert(d[i][j][1][1]))))
        ret[i] = l
    return ret

screensize = pygame.display.Info().current_w, pygame.display.Info().current_h

screen = pygame.display.set_mode(screensize, pygame.FULLSCREEN)
clock = pygame.time.Clock()

#------------ Font ------------
runewood_40 = pygame.font.Font("assets/Runewood.ttf", convert(40))
runewood_50 = pygame.font.Font("assets/Runewood.ttf", convert(50))
runewood_25 = pygame.font.Font("assets/Runewood.ttf", convert(25))

#------------ Main Menu ------------
MM_background = pygame.transform.scale(pygame.image.load("assets/main_menu/background.png").convert(),(convert(1920), convert(1080)))
MM_button_off = pygame.transform.scale(pygame.image.load("assets/main_menu/button_off.png").convert_alpha(),(convert(500), convert(450)))
MM_button_ng = pygame.transform.scale(pygame.image.load("assets/main_menu/button_ng.png").convert_alpha(),(convert(500), convert(450)))
MM_button_jg = pygame.transform.scale(pygame.image.load("assets/main_menu/button_jg.png").convert_alpha(),(convert(500), convert(450)))
MM_button_r = pygame.transform.scale(pygame.image.load("assets/main_menu/button_r.png").convert_alpha(),(convert(500), convert(450)))
MM_button_e = pygame.transform.scale(pygame.image.load("assets/main_menu/button_e.png").convert_alpha(),(convert(500), convert(450)))


#------------ New Game Menu ------------
NG_background = pygame.transform.scale(pygame.image.load("assets/NG_menu/background.png").convert(),(convert(1920), convert(1080)))
NG_menu_lock = pygame.transform.scale(pygame.image.load("assets/NG_menu/menu_lock.png").convert_alpha(),(convert(317), convert(315)))
NG_menu_off = pygame.transform.scale(pygame.image.load("assets/NG_menu/menu_off.png").convert_alpha(),(convert(317), convert(315)))
NG_menu_on = pygame.transform.scale(pygame.image.load("assets/NG_menu/menu_on.png").convert_alpha(),(convert(317), convert(315)))
NG_back_off = pygame.transform.scale(pygame.image.load("assets/NG_menu/back_off.png").convert_alpha(),(convert(278), convert(96)))
NG_back_on = pygame.transform.scale(pygame.image.load("assets/NG_menu/back_on.png").convert_alpha(),(convert(278), convert(96)))
NG_private_off = pygame.transform.scale(pygame.image.load("assets/NG_menu/private_off.png").convert_alpha(),(convert(112), convert(113)))
NG_private_on = pygame.transform.scale(pygame.image.load("assets/NG_menu/private_on.png").convert_alpha(),(convert(112), convert(113)))
NG_private_select = pygame.transform.scale(pygame.image.load("assets/NG_menu/private_select.png").convert_alpha(),(convert(112), convert(113)))
NG_password = pygame.transform.scale(pygame.image.load("assets/NG_menu/password.png").convert_alpha(),(convert(317), convert(332)))


#------------ Join Game Menu ------------
JG_background_games = pygame.transform.scale(pygame.image.load("assets/JG_menu/background_games.png").convert(),(convert(1920), convert(1080)))
JG_background_join = pygame.transform.scale(pygame.image.load("assets/JG_menu/background_join.png").convert(),(convert(1920), convert(1080)))
JG_background_join_password = pygame.transform.scale(pygame.image.load("assets/JG_menu/background_join_password.png").convert(),(convert(1920), convert(1080)))
JG_lock = pygame.transform.scale(pygame.image.load("assets/JG_menu/lock.png").convert_alpha(),(convert(30), convert(33)))
JG_highlight = pygame.transform.scale(pygame.image.load("assets/JG_menu/highlight.png").convert_alpha(),(convert(645), convert(51)))
JG_highlight_click = pygame.transform.scale(pygame.image.load("assets/JG_menu/highlight_click.png").convert_alpha(),(convert(645), convert(51)))
JG_join_off = pygame.transform.scale(pygame.image.load("assets/JG_menu/join_off.png").convert_alpha(),(convert(317), convert(111)))
JG_join_on = pygame.transform.scale(pygame.image.load("assets/JG_menu/join_on.png").convert_alpha(),(convert(317), convert(111)))
JG_join_lock = pygame.transform.scale(pygame.image.load("assets/JG_menu/join_lock.png").convert_alpha(),(convert(317), convert(111)))
JG_close_on = pygame.transform.scale(pygame.image.load("assets/JG_menu/close_on.png").convert_alpha(),(convert(112), convert(113)))
JG_close_off = pygame.transform.scale(pygame.image.load("assets/JG_menu/close_off.png").convert_alpha(),(convert(112), convert(113)))
JG_error_game_full = pygame.transform.scale(pygame.image.load("assets/JG_menu/error_game_full.png").convert_alpha(),(convert(1920), convert(1080)))
JG_error_incorrect_password = pygame.transform.scale(pygame.image.load("assets/JG_menu/error_incorrect_password.png").convert_alpha(),(convert(1920), convert(1080)))
JG_error_game_delete = pygame.transform.scale(pygame.image.load("assets/JG_menu/error_game_delete.png").convert_alpha(),(convert(1920), convert(1080)))
JG_refresh_off = pygame.transform.scale(pygame.image.load("assets/JG_menu/refresh_off.png").convert_alpha(),(convert(79), convert(79)))
JG_refresh_on = pygame.transform.scale(pygame.image.load("assets/JG_menu/refresh_on.png").convert_alpha(),(convert(79), convert(79)))
JG_error_game_already_started = pygame.transform.scale(pygame.image.load("assets/JG_menu/error_game_already_started.png").convert_alpha(),(convert(1920), convert(1080)))

#------------ Game assets ------------

#--- Game ---
G_background = pygame.transform.scale(pygame.image.load("assets/game/background.png").convert(),(convert(1920), convert(1080)))
G_template = pygame.transform.scale(pygame.image.load("assets/game/template.png").convert_alpha(),(convert(202), convert(214)))
G_avatar = {
            "griffon": pygame.transform.scale(pygame.image.load("assets/game/griffon.png").convert_alpha(),(convert(202), convert(214))),
            "jack_lantern": pygame.transform.scale(pygame.image.load("assets/game/jack_lantern.png").convert_alpha(),(convert(202), convert(214))),
            "minautore": pygame.transform.scale(pygame.image.load("assets/game/minautore.png").convert_alpha(),(convert(202), convert(214))),
            "momie": pygame.transform.scale(pygame.image.load("assets/game/momie.png").convert_alpha(),(convert(202), convert(214))),
            "sirene": pygame.transform.scale(pygame.image.load("assets/game/sirene.png").convert_alpha(),(convert(202), convert(214))),
            "skeleton": pygame.transform.scale(pygame.image.load("assets/game/skeleton.png").convert_alpha(),(convert(202), convert(214)))
            }
G_pos = convert_pos({
        2:[((868,9),(968, 195))],
        3:[((1440,52),(1540,238)), ((278,52),(378,238))],
        4:[((1548,269),(1648,455)), ((868,9),(968, 195)), ((170,269),(270,455))],
        5:[((1583,327),(1683, 513)), ((1157,19),(1257,205)), ((557,19),(657,205)), ((136,327),(236,513))],
        6:[((1583,478),(1683, 664)), ((1440,52),(1540,238)), ((868,9),(968, 195)), ((278,52),(378,238)), ((136,478),(236, 664))]
        })
G_click_to_play_on = pygame.transform.scale(pygame.image.load("assets/game/click_to_play_on.png").convert_alpha(),(convert(489), convert(208)))
G_click_to_play_off = pygame.transform.scale(pygame.image.load("assets/game/click_to_play_off.png").convert_alpha(),(convert(489), convert(208)))
G_waiting_for_players = [
    pygame.transform.scale(pygame.image.load("assets/game/waiting_for_players_1.png").convert_alpha(),(convert(758), convert(102))),
    pygame.transform.scale(pygame.image.load("assets/game/waiting_for_players_2.png").convert_alpha(),(convert(758), convert(102))),
    pygame.transform.scale(pygame.image.load("assets/game/waiting_for_players_3.png").convert_alpha(),(convert(758), convert(102)))
                        ]
G_rect_click_to_play = pygame.Rect(convert(1417), convert(858), convert(489), convert(208))

G_starting = [pygame.transform.scale(pygame.image.load("assets/game/starting_3.png").convert_alpha(),(convert(439), convert(253))),
              pygame.transform.scale(pygame.image.load("assets/game/starting_2.png").convert_alpha(),(convert(439), convert(253))),
              pygame.transform.scale(pygame.image.load("assets/game/starting_1.png").convert_alpha(),(convert(439), convert(253))),
              pygame.transform.scale(pygame.image.load("assets/game/starting_go.png").convert_alpha(),(convert(439), convert(253))),
             ]


#--- Bag animations---

BA_bag_highlight = pygame.transform.scale(pygame.image.load("assets/game/bag_highlight.png").convert_alpha(),(convert(190), convert(211)))
BA_bag_scale_up = [pygame.transform.scale_by(BA_bag_highlight, 1 + i/100) for i in range(11)] + [pygame.transform.scale_by(BA_bag_highlight, 1 + i/100) for i in range(10, -1, -1)]

BA_bag_left = pygame.transform.scale(pygame.image.load("assets/game/bag_rotation.png").convert_alpha(),(convert(480), convert(211)))
BA_bag_rotation = [pygame.transform.rotate(BA_bag_left, -5 + i) for i in range(11)] + [pygame.transform.rotate(BA_bag_left, -5 + i) for i in range(10, -1, -1)]

BA_light_halo = pygame.transform.scale(pygame.image.load("assets/game/light_halo.png").convert_alpha(),(convert(1000), convert(1000)))
BA_light_halo_rotations = [pygame.transform.rotate(BA_light_halo, 3*i) for i in range(120)]

BA_background_shadow = pygame.transform.scale(pygame.image.load("assets/game/background_shadow.png").convert_alpha(),(convert(1920), convert(1080)))


#------------ Keyboard ------------
K_maj = {"<": ">", ",": "?", ";": ".", ":": "/", "!": "§", "ù": "%",
            "*": "µ", "$": "£", "=": "+", ")": "°"}
K_alt = {"$": "¤", "=": "}", ")": "]", '3': "#", "4": "{", "5": "[",
            "6": "|", "0": "^"}
K_not_maj = {"1": "&", "2": "é", "3": '"', "4": "'",
                "5": "(", "6": "-", "7": "è", "8": "_", "9": "ç",
                "0": "à", "²": "²"}
