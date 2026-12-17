#problem statement: https://leetcode.com/problems/max-area-of-island/



class Solution:
    def dfs(self, grid, i, j, m, n):

        if i >= m or i < 0 or j >= n or j < 0 or grid[i][j] == 0:
            return 0

        else:
            grid[i][j] = 0
            ds = self.dfs(grid,i+1,j,m,n)
            us = self.dfs(grid,i-1,j,m,n)
            rs = self.dfs(grid,i,j+1,m,n)
            ls = self.dfs(grid,i,j-1,m,n)

        return ls + rs + us + ds + 1

    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        current_area = max_area = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    current_area = self.dfs(grid, i, j, m, n)
                    max_area = max(current_area, max_area)

        return max_area
        