from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import OpenGL.GLUT as glut
import numpy as np
import math

# Original square vertices
original_square = np.array([
    [150, 150, 1],
    [250, 150, 1],
    [250, 250, 1],
    [150, 250, 1]
], dtype=float)

transformed_square = None
transformation_name = ""

def translation_matrix(tx, ty):
    """Create 2D translation matrix"""
    return np.array([
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ], dtype=float)

def rotation_matrix(angle_deg, pivot_x, pivot_y):
    """Create 2D rotation matrix around a pivot point"""
    angle_rad = math.radians(angle_deg)
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    
    T1 = np.array([[1, 0, -pivot_x], [0, 1, -pivot_y], [0, 0, 1]])
    R = np.array([[cos_a, -sin_a, 0], [sin_a, cos_a, 0], [0, 0, 1]])
    T2 = np.array([[1, 0, pivot_x], [0, 1, pivot_y], [0, 0, 1]])
    
    return np.dot(T2, np.dot(R, T1))

def scaling_matrix(sx, sy, pivot_x, pivot_y):
    """Create 2D scaling matrix around a pivot point"""
    T1 = np.array([[1, 0, -pivot_x], [0, 1, -pivot_y], [0, 0, 1]])
    S = np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]])
    T2 = np.array([[1, 0, pivot_x], [0, 1, pivot_y], [0, 0, 1]])
    
    return np.dot(T2, np.dot(S, T1))

def reflection_x_axis():
    """Reflection about X-axis"""
    return np.array([[1, 0, 0], [0, -1, 0], [0, 0, 1]], dtype=float)

def shear_x_axis(shx, ref_y):
    """Shearing parallel to X-axis"""
    return np.array([[1, shx, -shx * ref_y], [0, 1, 0], [0, 0, 1]], dtype=float)

def apply_transformation(vertices, matrix):
    """Apply transformation matrix to vertices"""
    return np.dot(vertices, matrix.T)

def draw_square(vertices, color):
    """Draw a square given vertices"""
    glColor3f(*color)
    glBegin(GL_LINE_LOOP)
    for vertex in vertices:
        glVertex2f(vertex[0], vertex[1])
    glEnd()
def draw_text(x, y, text):
    """Draw text on screen"""
    glColor3f(1.0, 1.0, 0.0)
    glRasterPos2f(x, y)
    for char in text:
        # use the GLUT module namespace so the font constant is resolved reliably
        glut.glutBitmapCharacter(glut.GLUT_BITMAP_HELVETICA_12, ord(char))
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(char))

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw original square in white
    draw_square(original_square, (1.0, 1.0, 1.0))
    
    # Draw transformed square in yellow
    if transformed_square is not None:
        draw_square(transformed_square, (1.0, 1.0, 0.0))
    
    # Display transformation name
    if transformation_name:
        draw_text(10, 380, transformation_name)
    
    glFlush()

def keyboard(key, x, y):
    global transformed_square, transformation_name
    
    if key == b'1':
        # Composite 1: Translate -> Rotate -> Scale
        transformation_name = "Composite 1: Translate(50,30) -> Rotate(30deg) -> Scale(1.2x)"
        T = translation_matrix(50, 30)
        R = rotation_matrix(30, 200, 200)
        S = scaling_matrix(1.2, 1.2, 200, 200)
        composite = np.dot(S, np.dot(R, T))
        transformed_square = apply_transformation(original_square, composite)
        glutPostRedisplay()
        
    elif key == b'2':
        # Composite 2: Scale -> Rotate -> Translate
        transformation_name = "Composite 2: Scale(0.8x) -> Rotate(45deg) -> Translate(-50,50)"
        S = scaling_matrix(0.8, 0.8, 200, 200)
        R = rotation_matrix(45, 200, 200)
        T = translation_matrix(-50, 50)
        composite = np.dot(T, np.dot(R, S))
        transformed_square = apply_transformation(original_square, composite)
        glutPostRedisplay()
        
    elif key == b'3':
        # Composite 3: Rotate -> Shear -> Translate -> Scale
        transformation_name = "Composite 3: Rotate(20deg) -> Shear -> Translate -> Scale(1.3x)"
        R = rotation_matrix(20, 200, 200)
        SH = shear_x_axis(0.3, 200)
        T = translation_matrix(40, -30)
        S = scaling_matrix(1.3, 1.3, 200, 200)
        composite = np.dot(S, np.dot(T, np.dot(SH, R)))
        transformed_square = apply_transformation(original_square, composite)
        glutPostRedisplay()
        
    elif key == b'4':
        # Composite 4: Scale -> Translate -> Reflect -> Rotate
        transformation_name = "Composite 4: Scale(1.5x) -> Translate(60,0) -> Reflect(X) -> Rotate(60deg)"
        S = scaling_matrix(1.5, 1.5, 200, 200)
        T = translation_matrix(60, 0)
        REF = reflection_x_axis()
        R = rotation_matrix(60, 200, 200)
        composite = np.dot(R, np.dot(REF, np.dot(T, S)))
        transformed_square = apply_transformation(original_square, composite)
        glutPostRedisplay()
        
    elif key == b'5':
        # Composite 5: Complex transformation with 5 operations
        transformation_name = "Composite 5: Translate -> Rotate -> Scale -> Shear -> Translate"
        T1 = translation_matrix(30, 40)
        R = rotation_matrix(25, 200, 200)
        S = scaling_matrix(1.1, 1.1, 200, 200)
        SH = shear_x_axis(0.2, 200)
        T2 = translation_matrix(-20, 20)
        composite = np.dot(T2, np.dot(SH, np.dot(S, np.dot(R, T1))))
        transformed_square = apply_transformation(original_square, composite)
        glutPostRedisplay()
        
    elif key == b'r':
        # Reset
        transformed_square = None
        transformation_name = ""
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
    glutCreateWindow(b"Composite Transformations")
    
    print("Controls:")
    print("Press '1' for Composite Transform 1: Translate -> Rotate -> Scale")
    print("Press '2' for Composite Transform 2: Scale -> Rotate -> Translate")
    print("Press '3' for Composite Transform 3: Rotate -> Shear -> Translate -> Scale")
    print("Press '4' for Composite Transform 4: Scale -> Translate -> Reflect -> Rotate")
    print("Press '5' for Composite Transform 5: Complex (5 operations)")
    print("Press 'r' to reset")
    print("Press 'q' to quit")
    
    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutMainLoop()

if __name__ == "__main__":
    main()