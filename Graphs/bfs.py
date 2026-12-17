#problem statement: https://practice.geeksforgeeks.org/problems/bfs-traversal-of-graph/1?utm_source=gfg&utm_medium=article&utm_campaign=bottom_sticky_on_article


from collections import deque
class Solution:
    
    def bfs(self, adj):
        # code here
        #Remove
        #Mark Visited
        #Work
        #Add Visited
        
        q = deque()
        visited = [False]*len(adj)
        q.append(0)
        ans = []
        
        while len(q) > 0:
            front = q.popleft() #Remove
            
            if visited[front] == True:
                continue
            
            visited[front] = True #Mark Visited
            ans.append(front) #Work
            
            for neighbour in adj[front]:
                if visited[neighbour] == False:
                    q.append(neighbour) #Add Visited
                    
                    
        return ans
                
            
                
                
        