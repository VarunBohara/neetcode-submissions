class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea=0
        m=len(grid)
        n = len(grid[0])

        def dfs(i,j,m,n,grid):
            if i<0 or i>=m or j<0 or j>=n or grid[i][j]==0:
                return 0
            
            grid[i][j]=0
            this_max=1
            for dr,dc in [(0,1),(1,0),(0,-1),(-1,0)]:
                this_max+= dfs(i+dr, j+dc, m,n, grid)
            return this_max

        for i in range(m):
            for j in range(n):
                if grid[i][j]!=0:
                    maxArea = max(maxArea,dfs(i,j,m,n,grid))

        return maxArea
