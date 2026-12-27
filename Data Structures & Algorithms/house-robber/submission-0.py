class Solution:
    def rob(self, nums: List[int]) -> int:
        #given an array nums, where nums[i] represents the amount of money
        #the ith house is the neighbor of the i-1 and i+1 house
        #cannot rob 2 adjacent houses.
        #find the max amount of money 

        memo = {} 

        def dfs(i):

            #12 3 10 20 2

            if i >= len(nums):
                return 0
            
            if i in memo:
                return memo[i]

            memo[i] = max(nums[i] + dfs(i+2),dfs(i+1))
            
            return memo[i]
        
        return dfs(0)
