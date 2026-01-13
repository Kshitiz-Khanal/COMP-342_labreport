from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Region codes
INSIDE = 0  # 0000
LEFT = 1    # 0001
RIGHT = 2   # 0010
BOTTOM = 4  # 0100
TOP = 8     # 1000

x_min, y_min = 100, 100
x_max, y_max = 400, 400

# Line endpoints
lines = [
    [(50, 50), (450, 450)],     
    [(150, 50), (150, 450)],   
    [(50, 250), (450, 250)],     
    [(200, 200), (300, 300)],  
    [(50, 350), (200, 450)],     
]

def compute_code(x, y):
    code = INSIDE
    if x < x_min:
        code |= LEFT
    elif x > x_max:
        code |= RIGHT
    if y < y_min:
        code |= BOTTOM
    elif y > y_max:
        code |= TOP
    return code

def cohen_sutherland_clip(x1, y1, x2, y2):
    code1 = compute_code(x1, y1)
    code2 = compute_code(x2, y2)
    accept = False
    
    while True:
        if code1 == 0 and code2 == 0:
            # Both points inside
            accept = True
            break
        elif (code1 & code2) != 0:
            # Both points in same outside region
            break
        else:
            # Line needs clipping
            x, y = 0.0, 0.0
            
            # Pick point outside window
            code_out = code1 if code1 != 0 else code2
            
            # Find intersection point
            if code_out & TOP:
                x = x1 + (x2 - x1) * (y_max - y1) / (y2 - y1)
                y = y_max
            elif code_out & BOTTOM:
                x = x1 + (x2 - x1) * (y_min - y1) / (y2 - y1)
                y = y_min
            elif code_out & RIGHT:
                y = y1 + (y2 - y1) * (x_max - x1) / (x2 - x1)
                x = x_max
            elif code_out & LEFT:
                y = y1 + (y2 - y1) * (x_min - x1) / (x2 - x1)
                x = x_min
            
            # Replace point outside window with intersection
            if code_out == code1:
                x1, y1 = x, y
                code1 = compute_code(x1, y1)
            else:
                x2, y2 = x, y
                code2 = compute_code(x2, y2)
    
    if accept:
        return (x1, y1, x2, y2)
    return None

def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    gluOrtho2D(0.0, 500.0, 0.0, 500.0)

def draw_text(x, y, text):
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw clipping window
    glColor3f(0.0, 0.0, 1.0)
    glLineWidth(2.0)
    glBegin(GL_LINE_LOOP)
    glVertex2f(x_min, y_min)
    glVertex2f(x_max, y_min)
    glVertex2f(x_max, y_max)
    glVertex2f(x_min, y_max)
    glEnd()
    
    # Draw original lines in red
    glColor3f(1.0, 0.0, 0.0)
    glLineWidth(1.0)
    for line in lines:
        glBegin(GL_LINES)
        glVertex2f(line[0][0], line[0][1])
        glVertex2f(line[1][0], line[1][1])
        glEnd()
    
    # Draw clipped lines in green
    glColor3f(0.0, 1.0, 0.0)
    glLineWidth(3.0)
    for line in lines:
        result = cohen_sutherland_clip(line[0][0], line[0][1], line[1][0], line[1][1])
        if result:
            glBegin(GL_LINES)
            glVertex2f(result[0], result[1])
            glVertex2f(result[2], result[3])
            glEnd()
    
    # Draw title
    glColor3f(0.0, 0.0, 0.0)
    draw_text(150, 480, "Cohen-Sutherland Line Clipping")
    draw_text(120, 460, "Red: Original | Green: Clipped | Blue: Window")
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Cohen-Sutherland Line Clipping")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()