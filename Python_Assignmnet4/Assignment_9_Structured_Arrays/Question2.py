import numpy as np

# Define the structure for points
point_dtype = [
    ('x', 'i4'),
    ('y', 'i4')
]

# Create a structured array with point coordinates
points = np.array([
    (2, 3),
    (5, 7),
    (8, 1),
    (4, 6)
], dtype=point_dtype)

print("Points:")
print(points)

print("\nEuclidean Distance Between Each Pair of Points:")

# Calculate distance between each pair of points
for i in range(len(points)):
    for j in range(i + 1, len(points)):
        x1 = points[i]['x']
        y1 = points[i]['y']

        x2 = points[j]['x']
        y2 = points[j]['y']

        distance = np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

        print(f"Distance between Point {i+1} and Point {j+1}: {distance:.2f}")