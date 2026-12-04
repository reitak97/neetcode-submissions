class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        #dfs runnig dfs on every edge though
        n = len(edges)
        adj = [[] for _ in range(n+1)]


        def dfs(node,par):
            if visit[node]:
                return True
            
            visit[node] = True
            for nei in adj[node]:
                if nei == par:
                    continue
                if dfs(nei,node):
                    return True
            return False


        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
            visit = [False] * (n+1)

            #if cycle return a,b
            if dfs(a,-1):
                return [a,b]