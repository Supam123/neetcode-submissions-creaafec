class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj = {i:[] for i in range(n)}
        for v1,v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        visit = set()
        def dfs(node):
            visit.add(node)
            for nei in adj[node]:
                if nei not in visit:
                    dfs(nei)
        
        ans = 0
        for i in range(n):
            if i not in visit:
                ans +=1
                dfs(i)
        return ans
