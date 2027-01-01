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

        for char in s:
            
            #check if the closed is in brackets, and if so, then it's open must be in seen
            if char in brackets:
                if not seen or seen[-1] != brackets[char]:
                    return False
                seen.pop()
            #otherwise add to list
            else:
                seen.append(char)

        return not seen