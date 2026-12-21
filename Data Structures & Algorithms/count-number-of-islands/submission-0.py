class Solution:
    def bfs(self, i: int, j: int,grid: List[List[str]], visited:List[List[int]]):
        if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or visited[i][j] or grid[i][j] == "0":
            return
        visited[i][j] = 1
        self.bfs(i-1,j,grid,visited)
        self.bfs(i+1,j,grid,visited)
        self.bfs(i,j+1,grid,visited)
        self.bfs(i,j-1,grid,visited)


            
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visited = [[0]*n for _ in range(m)]
        island_counter = 0
        for i in range(m):
            for j in range(n):
                if not visited[i][j] and grid[i][j] == "1":   # new island found
                    self.bfs(i,j,grid,visited)
                    island_counter +=1

        return island_counter   
        
        