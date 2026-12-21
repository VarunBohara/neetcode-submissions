class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []

        r, c = len(heights), len(heights[0])
        p = [[False] * c for _ in range(r)]
        a = [[False] * c for _ in range(r)]
        d = [(1,0), (-1,0), (0,1), (0,-1)]

        def f(x, y, v):
            v[x][y] = True
            for i, j in d:
                nx, ny = x + i, y + j
                if 0 <= nx < r and 0 <= ny < c and not v[nx][ny] and heights[nx][ny] >= heights[x][y]:
                    f(nx, ny, v)

        for j in range(c):
            f(0, j, p)
            f(r - 1, j, a)

        for i in range(r):
            f(i, 0, p)
            f(i, c - 1, a)

        return [[i, j] for i in range(r) for j in range(c) if p[i][j] and a[i][j]]









        