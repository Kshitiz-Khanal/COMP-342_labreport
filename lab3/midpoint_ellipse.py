from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

def plot_ellipse_points(xc, yc, x, y):
    glBegin(GL_POINTS)
    glVertex2f(xc + x, yc + y)
    glVertex2f(xc - x, yc + y)
    glVertex2f(xc + x, yc - y)
    glVertex2f(xc - x, yc - y)
    glEnd()

def midpoint_ellipse(xc, yc, rx, ry):
    x = 0
    y = ry
    p1 = (ry * ry) - (rx * rx * ry) + (0.25 * rx * rx)
    dx = 2 * ry * ry * x
    dy = 2 * rx * rx * y
    while dx < dy:
        plot_ellipse_points(xc, yc, x, y)
        x += 1
        dx = dx + (2 * ry * ry)
        
        if p1 < 0:
            p1 = p1 + dx + (ry * ry)
        else:
            y -= 1
            dy = dy - (2 * rx * rx)
            p1 = p1 + dx - dy + (ry * ry)

    p2 = ((ry * ry) * ((x + 0.5) * (x + 0.5))) + ((rx * rx) * ((y - 1) * (y - 1))) - (rx * rx * ry * ry)
    
    while y >= 0:
        plot_ellipse_points(xc, yc, x, y)
        y -= 1
        dy = dy - (2 * rx * rx)
        
        if p2 > 0:
            p2 = p2 + (rx * rx) - dy
        else:
            x += 1
            dx = dx + (2 * ry * ry)
            p2 = p2 + dx - dy + (rx * rx)

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1.0, 1.0, 1.0)
    glPointSize(2.0)
    midpoint_ellipse(250, 250, 150, 100)
    
    glFlush()

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    gluOrtho2D(0.0, 500.0, 0.0, 500.0)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Midpoint Ellipse Algorithm")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()