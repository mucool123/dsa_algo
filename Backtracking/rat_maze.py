#problem: Rat in a Maze from GeeksforGeeks Link: https://practice.geeksforgeeks.org/problems/rat-in-a-maze-problem/1

class Solution:
    
    def moves(self, src_x, src_y, dst_x, dst_y, res, current, maze):
        
        if src_x == dst_x and src_y == dst_y:
            res.append(current)
            return
            
        if src_x > dst_x or src_y > dst_y or src_x < 0 or src_y < 0 or maze[src_x][src_y] == 0:
            return
        
        
        maze[src_x][src_y] = 0
        self.moves(src_x + 1 , src_y, dst_x, dst_y, res, current + "D", maze)
        self.moves(src_x, src_y - 1, dst_x, dst_y, res, current + "L", maze)
        self.moves(src_x, src_y + 1, dst_x, dst_y, res, current + "R", maze)
        self.moves(src_x - 1 , src_y, dst_x, dst_y, res, current + "U", maze)
        maze[src_x][src_y] = 1
        
        
    def ratInMaze(self, maze: list[list[int]]) -> list[str]:
        # code here
        res = []
        src_x = 0
        src_y = 0
        dst_x = len(maze) - 1
        dst_y = len(maze[0]) - 1
        
        self.moves(src_x, src_y, dst_x, dst_y, res, "", maze)
        return res
        
        
        