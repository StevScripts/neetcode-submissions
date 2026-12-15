class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        countHash = {}

        for i in range(len(nums)):
            countHash[nums[i]] = countHash.get(nums[i],0) + 1

        for num,count in countHash.items():
            if count % 2 == 1:
                return False

        return True

