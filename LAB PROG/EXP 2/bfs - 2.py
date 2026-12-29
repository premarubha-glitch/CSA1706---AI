from collections import deque
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [],
    4: [5],
    5: []
}
def bfs(graph, start):
    visited = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend(
                n for n in graph[node]
                if n not in visited
            )
    return visited
def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for node in graph[start]:
        if node not in visited:
            dfs(graph, node, visited)
    return visited
print("BFS Traversal:", bfs(graph, 1))
print("DFS Traversal:", dfs(graph, 1))
