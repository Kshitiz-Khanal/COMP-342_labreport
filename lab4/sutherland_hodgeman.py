from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Clipping window boundaries
x_min, y_min = 150, 150
x_max, y_max = 400, 400

# Original polygon vertices
polygon = [
    (100, 200),
    (300, 100),
    (450, 250),
    (400, 450),
    (200, 350),
    (50, 350)
]

def clip_polygon_component(vertices, edge):
    clipped = []
    
    if not vertices:
        return clipped
    
    for i in range(len(vertices)):
        current = vertices[i]
        next_vertex = vertices[(i + 1) % len(vertices)]

        current_inside = is_inside(current, edge)
        next_inside = is_inside(next_vertex, edge)
        
        if current_inside and next_inside:
            clipped.append(next_vertex)
        elif current_inside and not next_inside:
            intersection = get_intersection(current, next_vertex, edge)
            if intersection:
                clipped.append(intersection)
        elif not current_inside and next_inside:
            intersection = get_intersection(current, next_vertex, edge)
            if intersection:
                clipped.append(intersection)
            clipped.append(next_vertex)
    
    return clipped

def is_inside(vertex, edge):
    x, y = vertex
    
    if edge == 'left':
        return x >= x_min
    elif edge == 'right':
        return x <= x_max
    elif edge == 'bottom':
        return y >= y_min
    elif edge == 'top':
        return y <= y_max
    
    return False

def get_intersection(p1, p2, edge):
    x1, y1 = p1
    x2, y2 = p2
    
    if edge == 'left':
        if x2 - x1 == 0:
            return None
        t = (x_min - x1) / (x2 - x1)
        return (x_min, y1 + t * (y2 - y1))
    elif edge == 'right':
        if x2 - x1 == 0:
            return None
        t = (x_max - x1) / (x2 - x1)
        return (x_max, y1 + t * (y2 - y1))
    elif edge == 'bottom':
        if y2 - y1 == 0:
            return None
        t = (y_min - y1) / (y2 - y1)
        return (x1 + t * (x2 - x1), y_min)
    elif edge == 'top':
        if y2 - y1 == 0:
            return None
        t = (y_max - y1) / (y2 - y1)
        return (x1 + t * (x2 - x1), y_max)
    
    return None

def sutherland_hodgeman_clip(vertices):
    clipped = vertices
    
    for edge in ['left', 'right', 'bottom', 'top']:
        clipped = clip_polygon_component(clipped, edge)
        if not clipped:
            break
    
    return clipped

def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    gluOrtho2D(0.0, 500.0, 0.0, 500.0)

def draw_text(x, y, text):
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))

def draw_polygon(vertices, filled=False):
    """Draw a polygon"""
    if not vertices:
        return
    
    if filled:
        glBegin(GL_POLYGON)
    else:
        glBegin(GL_LINE_LOOP)
    
    for vertex in vertices:
        glVertex2f(vertex[0], vertex[1])
    
    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Draw clipping window
    glColor3f(0.0, 0.0, 1.0)
    glLineWidth(3.0)
    glBegin(GL_LINE_LOOP)
    glVertex2f(x_min, y_min)
    glVertex2f(x_max, y_min)
    glVertex2f(x_max, y_max)
    glVertex2f(x_min, y_max)
    glEnd()
    
    # Draw original polygon
    glColor3f(1.0, 0.0, 0.0)
    glLineWidth(2.0)
    draw_polygon(polygon, filled=False)
    
    # Draw clipped polygon
    clipped = sutherland_hodgeman_clip(polygon)
    if clipped:
        glColor3f(0.0, 0.8, 0.0)
        glLineWidth(1.0)
        draw_polygon(clipped, filled=True)
        
        glColor3f(0.0, 0.5, 0.0)
        glLineWidth(3.0)
        draw_polygon(clipped, filled=False)
    
    # Draw title
    glColor3f(0.0, 0.0, 0.0)
    draw_text(130, 480, "Sutherland-Hodgeman Polygon Clipping")
    draw_text(110, 460, "Red: Original | Green: Clipped | Blue: Window")
    
    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Sutherland-Hodgeman Polygon Clipping")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()