"""
3D Rotation Implementation
Rotates a 3D object around X, Y, and Z axes
"""
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Rotation angles
rx, ry, rz = 0.0, 0.0, 0.0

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
    glColor3f(1, 1, 1)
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
    global rx, ry, rz
    
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("3D Rotation")
    
    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)
    glEnable(GL_DEPTH_TEST)
    
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('Arial', 18)
    auto_rotate = False
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == KEYDOWN:
                if event.key == K_x:
                    rx += 10
                elif event.key == K_y:
                    ry += 10
                elif event.key == K_z:
                    rz += 10
                elif event.key == K_a:
                    auto_rotate = not auto_rotate
                elif event.key == K_r:
                    rx, ry, rz = 0.0, 0.0, 0.0
        
        if auto_rotate:
            ry += 1
            rx += 0.5
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        glPushMatrix()
        glRotatef(rx, 1, 0, 0)  # Rotate around X-axis
        glRotatef(ry, 0, 1, 0)  # Rotate around Y-axis
        glRotatef(rz, 0, 0, 1)  # Rotate around Z-axis
        draw_cube()
        glPopMatrix()
        
        # Display info
        display_surface = pygame.display.get_surface()
        texts = [
            f"Rotation: RX={rx:.1f}°, RY={ry:.1f}°, RZ={rz:.1f}°",
            "Controls: X (X-axis), Y (Y-axis), Z (Z-axis)",
            "A (Auto-rotate), R (Reset)"
        ]
        for i, text in enumerate(texts):
            text_surface = font.render(text, True, (255, 255, 255))
            display_surface.blit(text_surface, (10, 10 + i*25))
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()