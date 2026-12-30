class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        #given a string s, find the first non repeating character and return its index

        count = {}

        for char in s:
            if char not in count:
                count[char] = 1
            else:
                count[char] += 1
        
        for i,c in enumerate(s):
            
            if count[c] == 1:
                return i
            
        return -1