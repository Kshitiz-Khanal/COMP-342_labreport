from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Clipping window boundaries
x_min, y_min = 100, 100
x_max, y_max = 400, 400

# Line endpoints
lines = [
    [(50, 50), (450, 450)],      # Diagonal line crossing window
    [(150, 50), (150, 450)],     # Vertical line
    [(50, 250), (450, 250)],     # Horizontal line
    [(200, 200), (300, 300)],    # Line inside window
    [(50, 350), (200, 450)],     # Partially inside
    [(450, 100), (450, 400)],    # Line on right edge
]

def liang_barsky_clip(x1, y1, x2, y2):
    """Liang-Barsky line clipping algorithm"""
    dx = x2 - x1
    dy = y2 - y1
    
    # Parameters p and q for the four boundaries
    p = [-dx, dx, -dy, dy]
    q = [x1 - x_min, x_max - x1, y1 - y_min, y_max - y1]
    
    u1 = 0.0
    u2 = 1.0
    
    for i in range(4):
        if p[i] == 0:
            # Line is parallel to this boundary
            if q[i] < 0:
                # Line is outside this boundary
                return None
        else:
            t = q[i] / p[i]
            
            if p[i] < 0:
                # Entry point
                u1 = max(u1, t)
            else:
                # Exit point
                u2 = min(u2, t)
    
    if u1 > u2:
        # Line is completely outside
        return None
    
    # Calculate clipped endpoints
    x1_clip = x1 + u1 * dx
    y1_clip = y1 + u1 * dy
    x2_clip = x1 + u2 * dx
    y2_clip = y1 + u2 * dy
    
    return (x1_clip, y1_clip, x2_clip, y2_clip)

def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    gluOrtho2D(0.0, 500.0, 0.0, 500.0)

def draw_text(x, y, text):
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw clipping window
    glColor3f(0.0, 0.0, 1.0)
    glLineWidth(2.0)
    glBegin(GL_LINE_LOOP)
    glVertex2f(x_min, y_min)
    glVertex2f(x_max, y_min)
    glVertex2f(x_max, y_max)
    glVertex2f(x_min, y_max)
    glEnd()
    
    # Draw original lines in red
    glColor3f(1.0, 0.0, 0.0)
    glLineWidth(1.0)
    for line in lines:
        glBegin(GL_LINES)
        glVertex2f(line[0][0], line[0][1])
        glVertex2f(line[1][0], line[1][1])
        glEnd()
    
    # Draw clipped lines in green
    glColor3f(0.0, 1.0, 0.0)
    glLineWidth(3.0)
    for line in lines:
        result = liang_barsky_clip(line[0][0], line[0][1], line[1][0], line[1][1])
        if result:
            glBegin(GL_LINES)
            glVertex2f(result[0], result[1])
            glVertex2f(result[2], result[3])
            glEnd()
    
    # Draw title
    glColor3f(0.0, 0.0, 0.0)
    draw_text(160, 480, "Liang-Barsky Line Clipping")
    draw_text(120, 460, "Red: Original | Green: Clipped | Blue: Window")
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(650, 100)
    glutCreateWindow(b"Liang-Barsky Line Clipping")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()