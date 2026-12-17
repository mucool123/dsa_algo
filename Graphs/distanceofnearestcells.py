# Problem: Given a grid of 0s and 1s, find the distance of the nearest 0 for each cell.
#gfg link: https://practice.geeksforgeeks.org/problems/distance-of-nearest-cell-having-1-1587115620/1

from collections import deque

class Solution:
    def nearest(self, grid):
        q = deque()
        m = len(grid)
        n = len(grid[0])

        visited = [[False] * n for _ in range(m)]
        answer = [[0] * n for _ in range(m)]

        # Add all 1s to the queue
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    q.append([i, j, 0])
                    visited[i][j] = True

        directions = [
            [0, 1],
            [1, 0],
            [-1, 0],
            [0, -1]
        ]

        while q:
            row, column, distance = q.popleft()

            answer[row][column] = distance

            for direction in directions:
                new_row = row + direction[0]
                new_column = column + direction[1]

                if (0 <= new_row < m and
                    0 <= new_column < n and
                    not visited[new_row][new_column]):

                    visited[new_row][new_column] = True
                    q.append([new_row, new_column, distance + 1])

        return answer
