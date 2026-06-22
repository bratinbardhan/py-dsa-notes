from collections import deque


def bfs(graph, start):
    visited = {start}
    q = deque([start])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, []):
            if v not in visited:
                visited.add(v)
                q.append(v)
    return order


def dfs(graph, start, visited=None, order=None):
    if visited is None:
        visited = set()
        order = []
    visited.add(start)
    order.append(start)
    for v in graph.get(start, []):
        if v not in visited:
            dfs(graph, v, visited, order)
    return order


if __name__ == "__main__":
    g = {0: [1, 2], 1: [3], 2: [4], 3: [4], 4: []}
    print("bfs:", bfs(g, 0))
    print("dfs:", dfs(g, 0))
