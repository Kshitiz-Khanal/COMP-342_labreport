"""
3D Shearing Implementation
Deforms a 3D object along coordinate axes
"""
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np

# Shearing parameters
shear_xy, shear_xz = 0.0, 0.0
shear_yx, shear_yz = 0.0, 0.0
shear_zx, shear_zy = 0.0, 0.0

def apply_shear_matrix(shxy, shxz, shyx, shyz, shzx, shzy):
    """Apply custom shearing transformation matrix"""
    shear_matrix = np.array([
        [1.0, shxy, shxz, 0.0],
        [shyx, 1.0, shyz, 0.0],
        [shzx, shzy, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ], dtype=np.float32)
    
    # OpenGL uses column-major order
    shear_matrix = shear_matrix.T.flatten()
    glMultMatrixf(shear_matrix)

def draw_cube():
    """Draw a multicolored cube"""
    glBegin(GL_QUADS)
    
    # Front face - Red
    glColor3f(1, 0, 0)
    glVertex3f(-1, -1, 1)
    glVertex3f(1, -1, 1)
    glVertex3f(1, 1, 1)
    glVertex3f(-1, 1, 1)
    
    # Back face - Green
    glColor3f(0, 1, 0)
    glVertex3f(-1, -1, -1)
    glVertex3f(-1, 1, -1)
    glVertex3f(1, 1, -1)
    glVertex3f(1, -1, -1)
    
    # Top face - Blue
    glColor3f(0, 0, 1)
    glVertex3f(-1, 1, -1)
    glVertex3f(-1, 1, 1)
    glVertex3f(1, 1, 1)
    glVertex3f(1, 1, -1)
    
    # Bottom face - Yellow
    glColor3f(1, 1, 0)
    glVertex3f(-1, -1, -1)
    glVertex3f(1, -1, -1)
    glVertex3f(1, -1, 1)
    glVertex3f(-1, -1, 1)
    
    # Right face - Magenta
    glColor3f(1, 0, 1)
    glVertex3f(1, -1, -1)
    glVertex3f(1, 1, -1)
    glVertex3f(1, 1, 1)
    glVertex3f(1, -1, 1)
    
    # Left face - Cyan
    glColor3f(0, 1, 1)
    glVertex3f(-1, -1, -1)
    glVertex3f(-1, -1, 1)
    glVertex3f(-1, 1, 1)
    glVertex3f(-1, 1, -1)
    
    glEnd()
    
    # Draw edges
    glColor3f(0, 0, 0)
    glLineWidth(2)
    glBegin(GL_LINES)
    edges = [
        (-1,-1,1), (1,-1,1), (1,-1,1), (1,1,1), (1,1,1), (-1,1,1), (-1,1,1), (-1,-1,1),
        (-1,-1,-1), (1,-1,-1), (1,-1,-1), (1,1,-1), (1,1,-1), (-1,1,-1), (-1,1,-1), (-1,-1,-1),
        (-1,-1,1), (-1,-1,-1), (1,-1,1), (1,-1,-1), (1,1,1), (1,1,-1), (-1,1,1), (-1,1,-1)
    ]
    for vertex in edges:
        glVertex3fv(vertex)
    glEnd()

def main():
    global shear_xy, shear_xz, shear_yx, shear_yz, shear_zx, shear_zy
    
    pygame.init()
    display = (1000, 700)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("3D Shearing")
    
    # Setup perspective projection
    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_DEPTH_TEST)
    glClearColor(0.2, 0.2, 0.25, 1.0)
    
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('Arial', 16)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == KEYDOWN:
                step = 0.1
                if event.key == K_1:
                    shear_xy += step
                elif event.key == K_2:
                    shear_xy -= step
                elif event.key == K_3:
                    shear_xz += step
                elif event.key == K_4:
                    shear_xz -= step
                elif event.key == K_5:
                    shear_yx += step
                elif event.key == K_6:
                    shear_yx -= step
                elif event.key == K_7:
                    shear_yz += step
                elif event.key == K_8:
                    shear_yz -= step
                elif event.key == K_9:
                    shear_zx += step
                elif event.key == K_0:
                    shear_zx -= step
                elif event.key == K_MINUS:
                    shear_zy += step
                elif event.key == K_EQUALS:
                    shear_zy -= step
                elif event.key == K_r:
                    shear_xy = shear_xz = shear_yx = 0.0
                    shear_yz = shear_zx = shear_zy = 0.0
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        
        # Position camera to see 3 sides (isometric-like view)
        gluLookAt(4, 3, 6, 0, 0, 0, 0, 1, 0)
        
        glPushMatrix()
        apply_shear_matrix(shear_xy, shear_xz, shear_yx, 
                          shear_yz, shear_zx, shear_zy)
        draw_cube()
        glPopMatrix()
        
        # Display info
        display_surface = pygame.display.get_surface()
        texts = [
            f"Shear: XY={shear_xy:.2f}, XZ={shear_xz:.2f}",
            f"       YX={shear_yx:.2f}, YZ={shear_yz:.2f}",
            f"       ZX={shear_zx:.2f}, ZY={shear_zy:.2f}",
            "Keys: 1/2 (XY), 3/4 (XZ), 5/6 (YX)",
            "      7/8 (YZ), 9/0 (ZX), -/= (ZY), R (Reset)"
        ]
        for i, text in enumerate(texts):
            text_surface = font.render(text, True, (255, 255, 255))
            display_surface.blit(text_surface, (10, 10 + i*22))
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()