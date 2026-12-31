colors = ['Red', 'Green', 'Blue']
map = {
    'A': ['B', 'C'],
    'B': ['A', 'C'],
    'C': ['A', 'B']
}
result = {}
def coloring(region):
    if region == len(map):
        return True
    regions = list(map.keys())
    current = regions[region]
    for color in colors:
        if all(result.get(n) != color for n in map[current]):
            result[current] = color
            if coloring(region + 1):
                return True
            del result[current]
    return False
if coloring(0):
    print("Map Coloring:")
    for region, color in result.items():
        print(region, ":", color)
else:
    print("No solution")
