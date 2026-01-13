from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import numpy as np

# Original rectangle vertices
original_rectangle = np.array([
    [100, 150, 1],
    [200, 150, 1],
    [200, 250, 1],
    [100, 250, 1]
], dtype=float)

sheared_rectangle = None

def shear_x_axis(shx, ref_y):
    return np.array([
        [1, shx, -shx * ref_y],
        [0, 1, 0],
        [0, 0, 1]
    ], dtype=float)

def shear_y_axis(shy, ref_x):
    return np.array([
        [1, 0, 0],
        [shy, 1, -shy * ref_x],
        [0, 0, 1]
    ], dtype=float)

def apply_transformation(vertices, matrix):
    """Apply transformation matrix to vertices"""
    return np.dot(vertices, matrix.T)

def draw_rectangle(vertices, color):
    """Draw a rectangle given vertices"""
    glColor3f(*color)
    glBegin(GL_LINE_LOOP)
    for vertex in vertices:
        glVertex2f(vertex[0], vertex[1])
    glEnd()

def draw_reference_lines():
    """Draw reference lines"""
    glColor3f(0.3, 0.3, 0.3)
    glLineStipple(1, 0x00FF)
    glEnable(GL_LINE_STIPPLE)
    glBegin(GL_LINES)
    # Horizontal reference at y=150
    glVertex2f(0, 150)
    glVertex2f(400, 150)
    # Vertical reference at x=100
    glVertex2f(100, 0)
    glVertex2f(100, 400)
    glEnd()
    glDisable(GL_LINE_STIPPLE)

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw reference lines
    draw_reference_lines()
    
    # Draw original rectangle in white
    draw_rectangle(original_rectangle, (1.0, 1.0, 1.0))
    
    # Draw sheared rectangle in magenta
    if sheared_rectangle is not None:
        draw_rectangle(sheared_rectangle, (1.0, 0.0, 1.0))
    
    glFlush()

def keyboard(key, x, y):
    global sheared_rectangle
    
    if key == b'x':
        # Shear along X-axis with reference line y=150
        SH = shear_x_axis(0.5, 150)
        sheared_rectangle = apply_transformation(original_rectangle, SH)
        glutPostRedisplay()
    elif key == b'y':
        # Shear along Y-axis with reference line x=100
        SH = shear_y_axis(0.5, 100)
        sheared_rectangle = apply_transformation(original_rectangle, SH)
        glutPostRedisplay()
    elif key == b'b':
        # Both X and Y shearing
        SH_X = shear_x_axis(0.3, 150)
        SH_Y = shear_y_axis(0.3, 100)
        # Apply both transformations
        SH = np.dot(SH_Y, SH_X)
        sheared_rectangle = apply_transformation(original_rectangle, SH)
        glutPostRedisplay()
    elif key == b'r':
        # Reset
        sheared_rectangle = None
        glutPostRedisplay()
    elif key == b'q':
        exit(0)

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    gluOrtho2D(0.0, 400.0, 0.0, 400.0)
    glLineWidth(2.0)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"2D Shearing")
    
    print("Controls:")
    print("Press 'x' for X-axis shearing")
    print("Press 'y' for Y-axis shearing")
    print("Press 'b' for both X and Y shearing")
    print("Press 'r' to reset")
    print("Press 'q' to quit")
    
    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutMainLoop()

if __name__ == "__main__":
    main()