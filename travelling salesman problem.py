from itertools import permutations
cities = ['A', 'B', 'C']
distance = {
    ('A', 'B'): 10,
    ('A', 'C'): 15,
    ('B', 'C'): 20
}
min_cost = 999
best_route = []
for route in permutations(cities):
    cost = 0
    for i in range(len(route)-1):
        pair = (route[i], route[i+1])
        cost += distance.get(pair, distance.get(pair[::-1]))
    cost += distance.get((route[-1], route[0]),
                         distance.get((route[0], route[-1])))
    if cost < min_cost:
        min_cost = cost
        best_route = route
print("Best Route:", best_route)
print("Minimum Distance:", min_cost)
