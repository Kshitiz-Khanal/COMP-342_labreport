from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import numpy as np

# Original triangle vertices
original_triangle = np.array([
    [100, 100, 1],
    [200, 100, 1],
    [150, 200, 1]
], dtype=float)

translated_triangle = None

def translation_matrix(tx, ty):
    
    return np.array([
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ], dtype=float)

def apply_transformation(vertices, matrix):
    
    return np.dot(vertices, matrix.T)

def draw_triangle(vertices, color):
    
    glColor3f(*color)
    glBegin(GL_LINE_LOOP)
    for vertex in vertices:
        glVertex2f(vertex[0], vertex[1])
    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw original triangle in white
    draw_triangle(original_triangle, (1.0, 1.0, 1.0))
    
    # Draw translated triangle in red
    if translated_triangle is not None:
        draw_triangle(translated_triangle, (1.0, 0.0, 0.0))
    
    glFlush()

def keyboard(key, x, y):
    global translated_triangle
    
    if key == b't':
        # Translate by (100, 50)
        T = translation_matrix(100, 50)
        translated_triangle = apply_transformation(original_triangle, T)
        glutPostRedisplay()
    elif key == b'r':
        # Reset
        translated_triangle = None
        glutPostRedisplay()
    elif key == b'q':
        exit(0)

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    gluOrtho2D(0.0, 500.0, 0.0, 500.0)
    glLineWidth(2.0)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"2D Translation")
    
    print("Controls:")
    print("Press 't' to translate")
    print("Press 'r' to reset")
    print("Press 'q' to quit")
    
    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutMainLoop()

if __name__ == "__main__":
    main()