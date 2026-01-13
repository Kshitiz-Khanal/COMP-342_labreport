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
    glVertex2i(int(x), int(y))
    glEnd()

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    
    steps = abs(dx) if abs(dx) > abs(dy) else abs(dy)
    
    if steps == 0:
        plot_point(x1, y1)
        return
    
    x_inc = dx / steps
    y_inc = dy / steps
    
    x = x1
    y = y1
    
    for i in range(int(steps) + 1):
        plot_point(round(x), round(y))
        x += x_inc
        y += y_inc

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(0.0, 0.0, 0.0)
    glPointSize(2.0)
    
    # Draw line from (50, 100) to (400, 350)
    dda_line(50, 100, 400, 350)
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"DDA Line Drawing Algorithm")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()