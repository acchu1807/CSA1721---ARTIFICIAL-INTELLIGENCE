from collections import deque
start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
queue = deque([start])
visited = set()
while queue:
    state = queue.popleft()
    if state == goal:
        print("Goal Reached!")
        print(state)
        break
    if state not in visited:
        visited.add(state)
        pos = state.index(0)
        for move in [-3, 3, -1, 1]:
            new = pos + move
            if 0 <= new < 9 and not (move == -1 and pos % 3 == 0) and not (move == 1 and pos % 3 == 2):
                s = list(state)
                s[pos], s[new] = s[new], s[pos]
                queue.append(tuple(s))
