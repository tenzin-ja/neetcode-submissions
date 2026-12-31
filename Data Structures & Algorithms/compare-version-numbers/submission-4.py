class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        first = 0
        second = 0 

        n1,n2 = len(version1), len(version2)

        while first < n1 or second < n2:
            
            #these are reset to get the new value at each break
            num1,num2 = 0,0

            while first<n1 and version1[first] != '.':
                num1 = num1 * 10 + int(version1[first])
                first+=1
            
            while second<n2 and version2[second] != '.':
                num2 = num2 * 10 + int(version2[second])
                second+=1
            
            if num1>num2:
                return 1
            if num2>num1:
                return -1
            
            first+=1
            second+=1
        
        return 0