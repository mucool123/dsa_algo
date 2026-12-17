# Problem: https://practice.geeksforgeeks.org/problems/number-of-distinct-islands/1


class Solution:
    def dfs(self, grid, i, j, m, n, direction):
        if i >= m or i < 0 or j >= n or j < 0 or grid[i][j] == 'W':
            return ""
        
        else:
            grid[i][j] = 'W'
            ans = direction
            ans += self.dfs(grid,i+1,j,m,n,'D')
            ans += self.dfs(grid,i-1,j,m,n,'U')
            ans += self.dfs(grid,i,j+1,m,n,'R')
            ans += self.dfs(grid,i,j-1,m,n,'L')
            ans += 'B'
        
        return ans
        
    def countDistinctIslands(self, grid):
        # code here
        m = len(grid)
        n = len(grid[0])
        
        unique_ans = set()
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 'L':
                    value = self.dfs(grid, i, j, m, n, 'S')
                    unique_ans.add(value)
                    
                    
        return len(unique_ans)
                    
        