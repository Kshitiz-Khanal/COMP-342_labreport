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

def plot_symmetry(xc, yc, x, y):
    plot_point(xc + x, yc + y)
    plot_point(xc - x, yc + y)
    plot_point(xc + x, yc - y)
    plot_point(xc - x, yc - y)
    plot_point(xc + y, yc + x)
    plot_point(xc - y, yc + x)
    plot_point(xc + y, yc - x)
    plot_point(xc - y, yc - x)

def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = 1 - r
    
    plot_symmetry(xc, yc, x, y)
    
    while x < y:
        x += 1
        
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * x - 2 * y + 1
        
        plot_symmetry(xc, yc, x, y)

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(0.0, 0.0, 0.0)
    glPointSize(2.0)
    
    # Draw circle with center (250, 250) and radius 150
    midpoint_circle(250, 250, 150)
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Mid-Point Circle Drawing Algorithm")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()