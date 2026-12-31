class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        
        '''
        Given a string s, return the length of the last word in the string

        a word is a maximal substring consisting of non space char only
        '''
        length = 0
        for i in range(len(s) - 1, -1, -1):
            if s[i] != " ":
                while i>= 0 and s[i] != " ":
                    i-=1
                    length += 1

                return length


