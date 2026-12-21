from collections import deque
from typing import List

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return
        
        r_len, c_len = len(grid), len(grid[0])
        q = deque()

        for r in range(r_len):
            for c in range(c_len):
                if grid[r][c] == 0:
                    q.append((r, c))
        
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]

        while q:
            x, y = q.popleft()
            for dx, dy in dirs:
                nx, ny = x + dx, y + dy
                if 0 <= nx < r_len and 0 <= ny < c_len and grid[nx][ny] == 2147483647:
                    grid[nx][ny] = grid[x][y] + 1
                    q.append((nx, ny))
