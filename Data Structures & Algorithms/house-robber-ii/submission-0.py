class Solution:
    def rob(self, nums: List[int]) -> int:
        #given an array nums, where nums[i] represents the amount of money
        #the ith house is the neighbor of the i-1 and i+1 house
        #cannot rob 2 adjacent houses.
        #find the max amount of money 

        if len(nums) == 1:
            return nums[0]

        memo = {} 
        missing_first = nums[1:]
        missing_last = nums[:-1]
        def dfs(i,new):


            if i >= len(new):
                return 0
            
            if i in memo:
                return memo[i]

            memo[i] = max(new[i] + dfs(i+2,new),dfs(i+1,new))
            
            return memo[i]
        
        first = dfs(0,missing_first)
        memo = {}
        second = dfs(0,missing_last)

        return max(first,second)
