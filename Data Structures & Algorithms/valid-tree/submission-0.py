class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #Given n nodes from 0 to n-1
        #and nodes with undirected edges, determine if result is tree

        #what makes a tree? there must be no cycles and all connected


        seen = set()
        
        graph = defaultdict(list) #equalivent to defaultdict

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        '''
        0 :[1]
        1 :[0, 2]
        2 :[1,3]
        3: [1,2]
        4:[1]
        '''
        #we can use dfs here. iterate through the list
        #this should connect edges, and determine if an edge hits an 
        #already connected edge, ex 
        def dfs(node,parent):       #we take the current node and its parent

            seen.add(node)

            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                
                if neighbor in seen:
                    return True
                
                if dfs(neighbor,node):
                    return True
            return False
        if dfs(0,None): return False

        return len(seen) == n
            
            


            