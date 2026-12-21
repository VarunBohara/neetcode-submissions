class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        graph = {i: [] for i in range(n)}
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()

        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            for nei in graph[node]:
                if nei == parent:  # don’t go back to parent
                    continue
                if not dfs(nei, node):
                    return False
            return True

        # Run DFS from node 0
        if not dfs(0, -1):
            return False

        # Check if all nodes are connected
        return len(visited) == n
