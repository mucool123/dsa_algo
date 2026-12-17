#problem statement: https://practice.geeksforgeeks.org/problems/depth-first-traversal-for-a-graph/1?utm_source=gfg&utm_medium=article&utm_campaign=bottom_sticky_on_article


class Solution:
    def helper(self, source, visited, adj, ans):
        visited[source] = True
        ans.append(source)
        
        for neighbours in adj[source]:
            if visited[neighbours] == False:
                self.helper(neighbours, visited, adj, ans)
        
    def dfs(self, adj):
        # code here
        ans = []
        visited = [False]*len(adj)
        
        for i in range(len(adj)):
            if visited[i] == False:
                self.helper(i, visited, adj, ans)
                
        return ans
        