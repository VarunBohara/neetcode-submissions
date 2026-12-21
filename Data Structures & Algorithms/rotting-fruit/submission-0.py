class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        que = deque()
        cnt = 0
        ans = 0

        rows = len(grid)
        cols = len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    cnt += 1
                elif grid[i][j] == 2:
                    que.append((i, j, 0))

        dirs = [(1,0),(-1,0),(0,1),(0,-1)]

        while que:
            x, y, t = que.popleft()
            ans = max(ans, t)

            for m in dirs:
                nx = x + m[0]
                ny = y + m[1]

                if nx < 0 or ny < 0 or nx >= rows or ny >= cols:
                    continue
                if grid[nx][ny] == 1:
                    grid[nx][ny] = 2
                    cnt -= 1
                    que.append((nx, ny, t + 1))

        if cnt != 0:
            return -1
        return ans

        