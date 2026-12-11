
access_points = ["A", "B", "C", "D", "E"]

link_costs = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2)
]

link_costs.sort(key=lambda x: x[2])

parent = {point: point for point in access_points}

def find(point):
    if parent[point] != point:
        parent[point] = find(parent[point])
    return parent[point]

backbone_links = []
total_cost = 0

for point1, point2, cost in link_costs:
    if find(point1) != find(point2):
        backbone_links.append((point1, point2, cost))
        total_cost += cost
        parent[find(point1)] = find(point2)

print("Selected Backbone Links:")

for point1, point2, cost in backbone_links:
    print(f"{point1} -- {point2} : {cost}")

print("Total Cost:", total_cost)
