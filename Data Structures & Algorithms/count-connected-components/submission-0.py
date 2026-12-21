class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        graph = defaultdict(list)
        
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        count = 0
        visited = set()
        def dfs(idx, parent, visited):
            if idx in visited:
                return 
            visited.add(idx)
            for neigh in graph[idx]:
                if neigh == parent:
                    continue
                dfs(neigh, idx, visited)

        for idx in range(n):
            if idx not in visited:
                count+=1
                dfs(idx, -1, visited)

        return count
