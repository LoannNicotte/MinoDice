import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

vertices = (
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, -1),
    (1, -1, 1),
    (1, 1, 1),
    (-1, -1, 1),
    (-1, 1, 1)
)

faces = (
    (0, 1, 2, 3),  # face 1
    (3, 2, 7, 6),  # face 2
    (6, 7, 5, 4),  # face 3
    (4, 5, 1, 0),  # face 4
    (1, 5, 7, 2),  # face 5
    (4, 0, 3, 6),  # face 6
)

def load_textures():
    texture_ids = glGenTextures(6)
    for i in range(6):
        image = pygame.image.load(f"assets/dice_test/dice{i+1}.png")
        image_data = pygame.image.tostring(image, "RGB", True)
        width, height = image.get_size()

        glBindTexture(GL_TEXTURE_2D, texture_ids[i])
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, width, height, 0, GL_RGB, GL_UNSIGNED_BYTE, image_data)

    return texture_ids

def draw_cube(textures):
    for i, face in enumerate(faces):
        glBindTexture(GL_TEXTURE_2D, textures[i])  # ⬅️ en dehors du glBegin/glEnd !
        glBegin(GL_QUADS)
        glTexCoord2f(0, 0); glVertex3fv(vertices[face[0]])
        glTexCoord2f(1, 0); glVertex3fv(vertices[face[1]])
        glTexCoord2f(1, 1); glVertex3fv(vertices[face[2]])
        glTexCoord2f(0, 1); glVertex3fv(vertices[face[3]])
        glEnd()

def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    glEnable(GL_DEPTH_TEST)
    glEnable(GL_TEXTURE_2D)

    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)

    textures = load_textures()

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False

        glRotatef(1, 1, 1, 1)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw_cube(textures)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
