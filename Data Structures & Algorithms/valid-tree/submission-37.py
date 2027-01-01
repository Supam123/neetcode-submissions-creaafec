class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {i:[] for i in range(n)}

        for v1,v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        visit = set()
        def dfs(curr,prev):
            visit.add(curr)
            for nei in adj[curr]:
                if nei == prev:
                    continue
                if nei in visit:
                    return False
                if dfs(nei,curr) == False:
                    return False
            return True
        
        if dfs(0,-1) == True and len(visit) == n:
            return True
        else:
            return False
        