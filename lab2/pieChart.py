from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, 500.0, 0.0, 500.0)

def bresenham_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    
    x_step = 1 if x2 > x1 else -1
    y_step = 1 if y2 > y1 else -1
    
    x = x1
    y = y1
    
    if dx > dy:
        p = 2 * dy - dx
        for i in range(dx + 1):
            glVertex2i(x, y)
            if p >= 0:
                y += y_step
                p += 2 * dy - 2 * dx
            else:
                p += 2 * dy
            x += x_step
    else:
        p = 2 * dx - dy
        for i in range(dy + 1):
            glVertex2i(x, y)
            if p >= 0:
                x += x_step
                p += 2 * dx - 2 * dy
            else:
                p += 2 * dx
            y += y_step

def draw_pie_slice(xc, yc, radius, start_angle, end_angle, r, g, b):
    glColor3f(r, g, b)
    glBegin(GL_POLYGON)
    
    glVertex2i(xc, yc)
    
    angle = start_angle
    while angle <= end_angle:
        x = int(xc + radius * math.cos(math.radians(angle)))
        y = int(yc + radius * math.sin(math.radians(angle)))
        glVertex2i(x, y)
        angle += 1
    
    glEnd()
    
    # Draw border
    glColor3f(0.0, 0.0, 0.0)
    glBegin(GL_LINE_STRIP)
    bresenham_line(xc, yc, 
                   int(xc + radius * math.cos(math.radians(start_angle))),
                   int(yc + radius * math.sin(math.radians(start_angle))))
    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    xc = 250
    yc = 250
    radius = 150
    
    # Data
    data = [30, 25, 20, 15, 10]
    colors = [
        (1.0, 0.0, 0.0),  # Red
        (0.0, 1.0, 0.0),  # Green
        (0.0, 0.0, 1.0),  # Blue
        (1.0, 1.0, 0.0),  # Yellow
        (1.0, 0.0, 1.0)   # Magenta
    ]
    
    total = sum(data)
    angles = [(value / total) * 360 for value in data]
    
    start_angle = 0
    for i in range(len(data)):
        end_angle = start_angle + angles[i]
        draw_pie_slice(xc, yc, radius, start_angle, end_angle, 
                       colors[i][0], colors[i][1], colors[i][2])
        start_angle = end_angle
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Pie Chart")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()