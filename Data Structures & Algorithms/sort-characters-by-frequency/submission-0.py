from collections import Counter 

class Solution:
    def frequencySort(self, s: str) -> str:
        
        count = Counter(s)

        #create n buckets where n is # of char in s
        buckets = [[] for _ in range(len(s) + 1)]

        for element, freq in count.items():
            buckets[freq].append(element)
        
        ans = []

        for i in range(len(buckets)-1,0,-1):
            for char in buckets[i]:
                ans.append(char * i)

        return "".join(ans)