"""
3D Translation Implementation
Moves a 3D object in space by adding displacement values
"""
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Translation parameters
tx, ty, tz = 0.0, 0.0, 0.0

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
    global tx, ty, tz
    
    pygame.init()
    display = (1000, 700)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("3D Translation")
    
    # Setup perspective projection
    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_DEPTH_TEST)
    glClearColor(0.2, 0.2, 0.25, 1.0)
    
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('Arial', 18)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == KEYDOWN:
                if event.key == K_LEFT:
                    tx -= 0.2
                elif event.key == K_RIGHT:
                    tx += 0.2
                elif event.key == K_UP:
                    ty += 0.2
                elif event.key == K_DOWN:
                    ty -= 0.2
                elif event.key == K_w:
                    tz += 0.2
                elif event.key == K_s:
                    tz -= 0.2
                elif event.key == K_r:
                    tx, ty, tz = 0.0, 0.0, 0.0
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        
        # Position camera to see 3 sides (isometric-like view)
        gluLookAt(4, 3, 6, 0, 0, 0, 0, 1, 0)
        
        glPushMatrix()
        glTranslatef(tx, ty, tz)
        draw_cube()
        glPopMatrix()
        
        # Display info
        display_surface = pygame.display.get_surface()
        texts = [
            f"Translation: TX={tx:.2f}, TY={ty:.2f}, TZ={tz:.2f}",
            "Controls: Arrow Keys (X/Y), W/S (Z), R (Reset)"
        ]
        for i, text in enumerate(texts):
            text_surface = font.render(text, True, (255, 255, 255))
            display_surface.blit(text_surface, (10, 10 + i*25))
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()