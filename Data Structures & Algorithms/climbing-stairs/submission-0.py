class Solution:
    def climbStairs(self, n: int) -> int:
        #given n steps to the top of a staircase, either climb 1 or 2 steps at a time


        #top down, start with total number of steps
        #break down ways to go up the steps, either +1 or +2
        #store each unique occurance in memo, as long as its not >n
        memo = {}

        def dfs(n):
            
            #base case, if max stairs is 1
            if n <= 1:
                return 1
            
            #we already solved this number of steps, just return it
            if n in memo:
                return memo[n]
            
            memo[n] = dfs(n-1) + dfs(n-2)

            return memo[n]

        return dfs(n)
