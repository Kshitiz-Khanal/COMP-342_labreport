from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import numpy as np
import math

# Original rectangle vertices
original_rectangle = np.array([
    [150, 150, 1],
    [250, 150, 1],
    [250, 250, 1],
    [150, 250, 1]
], dtype=float)

rotated_rectangle = None

def rotation_matrix(angle_deg, pivot_x, pivot_y):
    """Create 2D rotation matrix around a pivot point using homogeneous coordinates"""
    angle_rad = math.radians(angle_deg)
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    
    # Translate to origin
    T1 = np.array([
        [1, 0, -pivot_x],
        [0, 1, -pivot_y],
        [0, 0, 1]
    ])
    
    # Rotate
    R = np.array([
        [cos_a, -sin_a, 0],
        [sin_a, cos_a, 0],
        [0, 0, 1]
    ])
    
    # Translate back
    T2 = np.array([
        [1, 0, pivot_x],
        [0, 1, pivot_y],
        [0, 0, 1]
    ])
    
    # Composite transformation: T2 * R * T1
    return np.dot(T2, np.dot(R, T1))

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

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw original rectangle in white
    draw_rectangle(original_rectangle, (1.0, 1.0, 1.0))
    
    # Draw rotated rectangle in green
    if rotated_rectangle is not None:
        draw_rectangle(rotated_rectangle, (0.0, 1.0, 0.0))
    
    glFlush()

def keyboard(key, x, y):
    global rotated_rectangle
    
    if key == b'r':
        # Rotate by 45 degrees around center (200, 200)
        R = rotation_matrix(45, 200, 200)
        rotated_rectangle = apply_transformation(original_rectangle, R)
        glutPostRedisplay()
    elif key == b'c':
        # Reset
        rotated_rectangle = None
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
    glutCreateWindow(b"2D Rotation")
    
    print("Controls:")
    print("Press 'r' to rotate 45 degrees")
    print("Press 'c' to reset")
    print("Press 'q' to quit")
    
    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutMainLoop()

if __name__ == "__main__":
    main()