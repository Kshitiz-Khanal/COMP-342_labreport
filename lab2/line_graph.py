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

def draw_line_graph(data_x, data_y):
    for i in range(len(data_x) - 1):
        dda_line(data_x[i], data_y[i], data_x[i + 1], data_y[i + 1])

def draw_data_points(data_x, data_y):
    glPointSize(8.0)
    glColor3f(1.0, 0.0, 0.0)
    for i in range(len(data_x)):
        plot_point(data_x[i], data_y[i])

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Sample data
    data_x = [50, 100, 150, 200, 250, 300, 350, 400]
    data_y = [100, 200, 150, 300, 250, 350, 320, 400]
    
    # Draw line graph
    glColor3f(0.0, 0.0, 1.0)
    glPointSize(2.0)
    draw_line_graph(data_x, data_y)
    
    # Draw data points
    draw_data_points(data_x, data_y)
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Line Graph using DDA")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()