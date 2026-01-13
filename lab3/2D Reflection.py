from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import numpy as np

CENTER = np.array([200, 200, 1])

original_triangle = np.array([
    [100, 100, 1],
    [200, 100, 1],
    [150, 200, 1]
], dtype=float)

reflected_triangle = None

def translate(tx, ty):
    return np.array([
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ], dtype=float)

def reflection_x_axis():
    return np.array([
        [1, 0, 0],
        [0, -1, 0],
        [0, 0, 1]
    ], dtype=float)

def reflection_y_axis():
    return np.array([
        [-1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ], dtype=float)

def reflection_origin():
    return np.array([
        [-1, 0, 0],
        [0, -1, 0],
        [0, 0, 1]
    ], dtype=float)

def reflection_y_eq_x():
    return np.array([
        [0, 1, 0],
        [1, 0, 0],
        [0, 0, 1]
    ], dtype=float)

def apply_reflection(vertices, R):
    T1 = translate(-CENTER[0], -CENTER[1])
    T2 = translate(CENTER[0], CENTER[1])
    M = T2 @ R @ T1
    return vertices @ M.T

def draw_triangle(vertices, color):
    glColor3f(*color)
    glBegin(GL_LINE_LOOP)
    for v in vertices:
        glVertex2f(v[0], v[1])
    glEnd()

def draw_axes():
    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_LINES)
    glVertex2f(0, 200)
    glVertex2f(400, 200)
    glVertex2f(200, 0)
    glVertex2f(200, 400)
    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    draw_axes()
    draw_triangle(original_triangle, (1, 1, 1))
    if reflected_triangle is not None:
        draw_triangle(reflected_triangle, (0, 1, 1))
    glFlush()


# ---------- Keyboard ----------

def keyboard(key, x, y):
    global reflected_triangle

    if key == b'x':
        reflected_triangle = apply_reflection(original_triangle, reflection_x_axis())
    elif key == b'y':
        reflected_triangle = apply_reflection(original_triangle, reflection_y_axis())
    elif key == b'o':
        reflected_triangle = apply_reflection(original_triangle, reflection_origin())
    elif key == b'l':
        reflected_triangle = apply_reflection(original_triangle, reflection_y_eq_x())
    elif key == b'r':
        reflected_triangle = None
    elif key == b'q':
        exit(0)

    glutPostRedisplay()


# ---------- Init ----------

def init():
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 400, 0, 400)
    glLineWidth(2)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutCreateWindow(b"2D Reflection (Fixed)")
    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutMainLoop()

if __name__ == "__main__":
    main()
