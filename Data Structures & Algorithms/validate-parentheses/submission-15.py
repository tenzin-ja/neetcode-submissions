class Solution:
    def isValid(self, s: str) -> bool:
        '''
        create a hashmap of open and closed parenthesis
        we want to push all of the seen brackets into a seen set
        pop them as we move through s
        '''

        #if we see a closed bracket(if char in brackets) there must be a matching open bracket in seen
        brackets = {']':'[', '}':'{',')':'('}
        seen = []

        for i in range(len(s)):
            
            #check if the closed is in brackets, and if so, then it's open must be in seen
            if len(seen) > 0:
                if s[i] in brackets and brackets[s[i]] == seen[-1]:
                    seen.pop()
                else:
                    seen.append(s[i])
            #otherwise add to list
            else:
                seen.append(s[i])

        return not seen