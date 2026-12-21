class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])
        pacific = [[False] * cols for _ in range(rows)]
        atlantic = [[False] * cols for _ in range(rows)]
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        def explore(row, col, visited):
            visited[row][col] = True
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc] and heights[nr][nc] >= heights[row][col]:
                    explore(nr, nc, visited)

        for col in range(cols):
            explore(0, col, pacific)
            explore(rows - 1, col, atlantic)

        for row in range(rows):
            explore(row, 0, pacific)
            explore(row, cols - 1, atlantic)

        return [[i, j] for i in range(rows) for j in range(cols) if pacific[i][j] and atlantic[i][j]]









        