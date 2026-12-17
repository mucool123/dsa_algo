#problem statement: https://practice.geeksforgeeks.org/problems/number-of-provinces/1?utm_source=gfg&utm_medium=article&utm_campaign=bottom_sticky_on_article

#time complexity: O(V+E)
#space complexity: O(V)

class Solution:
    
    def helper(self, src, visited, graph):
        visited[src] = True

        for neighbour in graph[src]:
            if visited[neighbour] is False:
                self.helper(neighbour, visited, graph)

    def countConnected(self, V, edges):
        # code here 
        graph = [[] for _ in range(V)]

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = [False]*V
        counter = 0

        for i in range(V):
            if visited[i] is False:
                counter+=1
                self.helper(i, visited, graph)

        return counter