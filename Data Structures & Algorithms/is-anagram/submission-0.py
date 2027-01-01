class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        we're given two strings, and need to determine if they are anagrams
        looks like a hashmap problem, compare them afterwards to determine if they match
        '''

        if len(s) != len(t):
            return False
        
        count1,count2 = {},{}

        for char in s:
            if char in count1:
                count1[char] += 1
            else:
                count1[char] = 1
            
        for char in t:
            if char in count2:
                count2[char] += 1
            else:
                count2[char] = 1
        
        return count1 == count2