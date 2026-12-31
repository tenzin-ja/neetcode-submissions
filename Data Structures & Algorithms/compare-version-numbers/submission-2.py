class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        '''
        two pointer problem, we are comparing two lists and determining
        at what point does the version number show its greater than the other
        '''
        first = 0
        second = 0

        n1, n2 = len(version1), len(version2)

        while first < n1 or second < n2:
            #num1 and num2 will be set to 0 every run 
            #they'll be used to compare gather the values in the inner loops
            num1,num2 = 0,0

            #loop iterates till we meet a '.' we size up the num for each digit after it
            while first < n1 and version1[first] != '.':
                #the *10 moves the last digit up a place, ex 1 to 10 + 5 
                #must wrap the version1[first] because its a string
                num1 = num1 * 10 + int(version1[first])
                first += 1

            while second < n2 and version2[second] != '.':
                num2 = num2 * 10 + int(version2[second])
                second += 1

            #compare numbers at each break, return according values
            if num1 > num2:
                return 1
            elif num1 < num2:
                return -1

            # Skip past the '.' for the next revision
            first += 1
            second += 1

        return 0