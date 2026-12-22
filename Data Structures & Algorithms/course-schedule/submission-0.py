class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        #array where index = cord([a,b])
        #must take b before a
        #total courses numcourses
        #return true if you can finish all courses

        #determine cycles
        #determine generally there are less courses then max

        #if there is a cycle, i.e in order to take course b, it takes you to needed to taking course a. then return false

        g = defaultdict(list)
        #convience
        courses = prerequisites

        for a,b in courses:
            g[a].append(b)
        
        UNVISITED = 0
        VISTING = 1
        VISITED = 2

        states = [UNVISITED] * numCourses

        #this dfs will determine if graph contains a cycle
        def dfs(node):
            state = states[node]

            if state == VISITED: return True
            elif state == VISTING: return False

            states[node] = VISTING

            for nei in g[node]:
                if not dfs(nei): 
                    return False

            states[node] = VISITED
            return True

        for i in range(numCourses):

            #if dfs returns false aka cycle
            if not dfs(i):
                return False

        return True



