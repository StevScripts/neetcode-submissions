class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numsHashCount = {}

        for number in nums:
            numsHashCount[number] = numsHashCount.get(number,0) + 1

        
        numsHashCount = sorted(numsHashCount.items(),key = lambda val: val[1], reverse = True)

        numsCountList = [numsHashCount[i][0] for i in range(len(numsHashCount))]

        return numsCountList[:k]