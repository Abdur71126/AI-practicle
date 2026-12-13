
import heapq

goal = (1,2,3,4,5,6,7,8,0)

# Heuristic function
def h(state):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])

# A* algorithm
def astar(start):
    pq = [(h(start), 0, start, [start])]
    visited = {start: 0}

    while pq:
        f, g, state, path = heapq.heappop(pq)

        if state == goal:
            return path

        if g != visited[state]:
            continue

        pos = state.index(0)
        row, col = pos // 3, pos % 3

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            r, c = row + dr, col + dc

            if 0 <= r < 3 and 0 <= c < 3:
                new_pos = r * 3 + c
                new = list(state)
                new[pos], new[new_pos] = new[new_pos], new[pos]
                new = tuple(new)

                if new not in visited or g + 1 < visited[new]:
                    visited[new] = g + 1
                    heapq.heappush(pq, (g + 1 + h(new), g + 1, new, path + [new]))

    return None

# Initial state
start = (1,2,3,4,0,6,7,5,8)

# Print solution
ans = astar(start)

if ans:
    for step, state in enumerate(ans):
        print("Step", step)
        for i in range(0, 9, 3):
            print(state[i:i+3])
    print("Total moves:", len(ans)-1)
else:
    print("No solution")
