class Polygon:
    def __init__(self, vertices):
        if not isinstance(vertices, list) or not all(isinstance(v, tuple) and len(v) == 2 for v in vertices):
            print("Vertices must have a list of (x,y) coordinates")
        if len(vertices) < 3:
            print("Polygons must have 3 vertices or more")
        self.vertices = vertices

    def area(self):
        n = len(self.vertices)
        area = 0.0

        for i in range(n):
            x1, y1 = self.vertices[i]
            x2, y2 = self.vertices[(i + 1) % n]
            area += (x1*y2) - (x2*y1)

        return abs(area / 2.0)

if __name__ == "__main__":
    triangle_vertices = [(0, 0), (4, 0), (2, 3)]
    triangle = Polygon(triangle_vertices)
    print(f"Area of the triangle: {triangle.area()}")

    # Define vertices for a quadrilateral (square)
    square_vertices = [(0, 0), (0, 5), (5, 5), (5, 0)]
    square = Polygon(square_vertices)
    print(f"Area of the square: {square.area()}")

    # Define vertices for an irregular polygon
    irregular_polygon_vertices = [(1, 1), (3, 4), (6, 2), (4, 0), (2, 2)]
    irregular_polygon = Polygon(irregular_polygon_vertices)
    print(f"Area of the irregular polygon: {irregular_polygon.area()}")

    # Example of invalid input
    try:
        invalid_polygon = Polygon([(0,0), (1,1)]) # Less than 3 vertices
    except ValueError as e:
        print(f"Error: {e}")