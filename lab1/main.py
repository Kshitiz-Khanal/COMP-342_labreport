import pygame
from pygame.locals import DOUBLEBUF, OPENGL

# Initialize pygame to create OpenGL context
pygame.init()

# Create a minimal OpenGL window (just to access OpenGL functions)
pygame.display.set_mode((1, 1), DOUBLEBUF | OPENGL)

# Function to get the screen resolution
def get_screen_resolution():
    info = pygame.display.Info()
    width = info.current_w
    height = info.current_h
    return width, height

# Print resolution
width, height = get_screen_resolution()
print(f"Your Screen Resolution: {width} x {height}")

pygame.quit()
