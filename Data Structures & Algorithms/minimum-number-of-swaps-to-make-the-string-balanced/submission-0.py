class Solution:
    def minSwaps(self, s: str) -> int:
        swaps,maxSwaps = 0,0

        for i in range(len(s)):
            if s[i] == '[':
                swaps -= 1
            elif s[i] == ']':
                swaps += 1

            maxSwaps = max(maxSwaps,swaps)
        
        return (maxSwaps+1)//2
        