from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, 500.0, 0.0, 500.0)

def plot_point(x, y):
    glBegin(GL_POINTS)
    glVertex2i(x, y)
    glEnd()

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    
    x_step = 1 if x2 > x1 else -1
    y_step = 1 if y2 > y1 else -1
    
    x = x1
    y = y1
    
    # Case 1: |m| < 1
    if dx > dy:
        p = 2 * dy - dx
        
        for i in range(dx + 1):
            plot_point(x, y)
            
            if p >= 0:
                y += y_step
                p += 2 * dy - 2 * dx
            else:
                p += 2 * dy
            
            x += x_step
    
    # Case 2: |m| >= 1
    else:
        p = 2 * dx - dy
        
        for i in range(dy + 1):
            plot_point(x, y)
            
            if p >= 0:
                x += x_step
                p += 2 * dx - 2 * dy
            else:
                p += 2 * dx
            
            y += y_step

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(2.0)
    
    # Line with |m| < 1 (red)
    glColor3f(1.0, 0.0, 0.0)
    bresenham_line(50, 100, 400, 200)
    
    # Line with |m| >= 1 (blue)
    glColor3f(0.0, 0.0, 1.0)
    bresenham_line(100, 50, 200, 400)
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Bresenham Line Drawing Algorithm")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()