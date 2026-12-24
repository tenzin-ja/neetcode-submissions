class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        #undirected graph of n nodes, and list of edge connections

        #we first want to get the nodes and their neighbors
        graph = defaultdict(list)

        #find the neighbors of each node
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        seen = set()
        
        #we recurse till we've reached all nodes in the component
        def dfs(node):

            seen.add(node)
            
            for neighbor in graph[node]:
        
                if neighbor in seen:
                    continue
                else:
                    dfs(neighbor)

        counter = 0
        for node in range(n):
            if node not in seen:
                dfs(node)
                counter += 1
        return counter



            
            

        

        