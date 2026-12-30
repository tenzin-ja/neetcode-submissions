from collections import Counter 

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        
        #given two strings, return true if ransomNote can be constructured using the letters
        #from magazine, else false

        #restrictions: each char in magazine can only be used once in ransomNote
        #idea wouold be to use a set here, since we don't want repeats

        #we can just create a count for char occurance in ransomenote, iterate throgh magazine 
        #remove each count for letter if theres a match, and remove from magazine

        
        count = Counter(ransomNote)

        print(count)

        for char in magazine:
            if char in count and count[char] > 0:
                count[char] -= 1
                if count[char] == 0:
                    count.pop(char)
        
        if not count:
            return True
        
        return False