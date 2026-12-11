class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands_count = 0
        rows = len(grid)
        cols = len(grid[0])
        visited_map = [[False for _ in range(cols)] for _ in range(rows)]
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if visited_map[row][col]:
                    pass
                elif grid[row][col] == "1":
                    islands_count += 1
                    self.dfs(visited_map, grid, row, col)
                else:
                    continue
        return islands_count
    

    def dfs(self, visited_map, grid, row, col):
        if grid[row][col] != "1" or visited_map[row][col]:
            return
        visited_map[row][col] = True

        if row < len(grid) - 1:
            self.dfs(visited_map, grid, row + 1, col)
        if row > 0:
            self.dfs(visited_map, grid, row - 1, col)
        if col < len(grid[0]) - 1:
            self.dfs(visited_map, grid, row, col + 1)
        if col > 0:
            self.dfs(visited_map, grid, row, col - 1)