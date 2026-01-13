"""
Perspective Projection Implementation
Demonstrates depth perception in 3D graphics
Objects farther away appear smaller (perspective effect)
"""
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Camera position
camera_z = 5.0
fov = 45.0

def draw_cube(size=1.0):
    """Draw a multicolored cube with specified size"""
    s = size
    glBegin(GL_QUADS)
    
    # Front face - Red
    glColor3f(1, 0, 0)
    glVertex3f(-s, -s, s)
    glVertex3f(s, -s, s)
    glVertex3f(s, s, s)
    glVertex3f(-s, s, s)
    
    # Back face - Green
    glColor3f(0, 1, 0)
    glVertex3f(-s, -s, -s)
    glVertex3f(-s, s, -s)
    glVertex3f(s, s, -s)
    glVertex3f(s, -s, -s)
    
    # Top face - Blue
    glColor3f(0, 0, 1)
    glVertex3f(-s, s, -s)
    glVertex3f(-s, s, s)
    glVertex3f(s, s, s)
    glVertex3f(s, s, -s)
    
    # Bottom face - Yellow
    glColor3f(1, 1, 0)
    glVertex3f(-s, -s, -s)
    glVertex3f(s, -s, -s)
    glVertex3f(s, -s, s)
    glVertex3f(-s, -s, s)
    
    # Right face - Magenta
    glColor3f(1, 0, 1)
    glVertex3f(s, -s, -s)
    glVertex3f(s, s, -s)
    glVertex3f(s, s, s)
    glVertex3f(s, -s, s)
    
    # Left face - Cyan
    glColor3f(0, 1, 1)
    glVertex3f(-s, -s, -s)
    glVertex3f(-s, -s, s)
    glVertex3f(-s, s, s)
    glVertex3f(-s, s, -s)
    
    glEnd()
    
    # Draw edges
    glColor3f(1, 1, 1)
    glLineWidth(2)
    glBegin(GL_LINES)
    edges = [
        (-s,-s,s), (s,-s,s), (s,-s,s), (s,s,s), (s,s,s), (-s,s,s), (-s,s,s), (-s,-s,s),
        (-s,-s,-s), (s,-s,-s), (s,-s,-s), (s,s,-s), (s,s,-s), (-s,s,-s), (-s,s,-s), (-s,-s,-s),
        (-s,-s,s), (-s,-s,-s), (s,-s,s), (s,-s,-s), (s,s,s), (s,s,-s), (-s,s,s), (-s,s,-s)
    ]
    for vertex in edges:
        glVertex3fv(vertex)
    glEnd()

def setup_perspective(display, fov_angle):
    """Setup perspective projection matrix"""
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fov_angle, (display[0] / display[1]), 0.1, 50.0)
    glMatrixMode(GL_MODELVIEW)

def main():
    global camera_z, fov
    
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Perspective Projection")
    
    setup_perspective(display, fov)
    glEnable(GL_DEPTH_TEST)
    
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('Arial', 18)
    
    cube_positions = [
        (0, 0, -5),
        (-3, 0, -7),
        (3, 0, -7),
        (0, 3, -10),
        (0, -3, -10)
    ]
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == KEYDOWN:
                if event.key == K_UP:
                    camera_z -= 0.5
                elif event.key == K_DOWN:
                    camera_z += 0.5
                elif event.key == K_EQUALS:
                    fov = max(10, fov - 5)
                    setup_perspective(display, fov)
                elif event.key == K_MINUS:
                    fov = min(120, fov + 5)
                    setup_perspective(display, fov)
                elif event.key == K_r:
                    camera_z = 5.0
                    fov = 45.0
                    setup_perspective(display, fov)
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        
        # Setup camera
        gluLookAt(0, 0, camera_z, 0, 0, 0, 0, 1, 0)
        
        # Draw multiple cubes at different depths
        for pos in cube_positions:
            glPushMatrix()
            glTranslatef(*pos)
            draw_cube(0.8)
            glPopMatrix()
        
        # Display info
        display_surface = pygame.display.get_surface()
        texts = [
            f"Perspective Projection - FOV: {fov:.0f}°",
            f"Camera Distance: {camera_z:.2f}",
            "Controls: UP/DOWN (Move camera)",
            "+/- (Adjust FOV), R (Reset)"
        ]
        for i, text in enumerate(texts):
            text_surface = font.render(text, True, (255, 255, 255))
            display_surface.blit(text_surface, (10, 10 + i*25))
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()