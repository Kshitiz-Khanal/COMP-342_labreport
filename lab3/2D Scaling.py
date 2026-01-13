from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import numpy as np

# Original triangle vertices
original_triangle = np.array([
    [150, 150, 1],
    [250, 150, 1],
    [200, 250, 1]
], dtype=float)

scaled_triangle = None

def scaling_matrix(sx, sy, pivot_x, pivot_y):
    """Create 2D scaling matrix around a pivot point using homogeneous coordinates"""
    # Translate to origin
    T1 = np.array([
        [1, 0, -pivot_x],
        [0, 1, -pivot_y],
        [0, 0, 1]
    ])
    
    # Scale
    S = np.array([
        [sx, 0, 0],
        [0, sy, 0],
        [0, 0, 1]
    ])
    
    # Translate back
    T2 = np.array([
        [1, 0, pivot_x],
        [0, 1, pivot_y],
        [0, 0, 1]
    ])
    
    # Composite transformation: T2 * S * T1
    return np.dot(T2, np.dot(S, T1))

def apply_transformation(vertices, matrix):
    """Apply transformation matrix to vertices"""
    return np.dot(vertices, matrix.T)

def draw_triangle(vertices, color):
    """Draw a triangle given vertices"""
    glColor3f(*color)
    glBegin(GL_LINE_LOOP)
    for vertex in vertices:
        glVertex2f(vertex[0], vertex[1])
    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw original triangle in white
    draw_triangle(original_triangle, (1.0, 1.0, 1.0))
    
    # Draw scaled triangle in blue
    if scaled_triangle is not None:
        draw_triangle(scaled_triangle, (0.0, 0.0, 1.0))
    
    glFlush()

def keyboard(key, x, y):
    global scaled_triangle
    
    if key == b'u':
        # Scale up (1.5x) around center
        center_x = 200
        center_y = 183.33
        S = scaling_matrix(1.5, 1.5, center_x, center_y)
        scaled_triangle = apply_transformation(original_triangle, S)
        glutPostRedisplay()
    elif key == b'd':
        # Scale down (0.5x) around center
        center_x = 200
        center_y = 183.33
        S = scaling_matrix(0.5, 0.5, center_x, center_y)
        scaled_triangle = apply_transformation(original_triangle, S)
        glutPostRedisplay()
    elif key == b'n':
        # Non-uniform scaling (2x horizontal, 0.5x vertical)
        center_x = 200
        center_y = 183.33
        S = scaling_matrix(2.0, 0.5, center_x, center_y)
        scaled_triangle = apply_transformation(original_triangle, S)
        glutPostRedisplay()
    elif key == b'r':
        # Reset
        scaled_triangle = None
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
    glutCreateWindow(b"2D Scaling")
    
    print("Controls:")
    print("Press 'u' to scale up (1.5x)")
    print("Press 'd' to scale down (0.5x)")
    print("Press 'n' for non-uniform scaling")
    print("Press 'r' to reset")
    print("Press 'q' to quit")
    
    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutMainLoop()

if __name__ == "__main__":
    main()