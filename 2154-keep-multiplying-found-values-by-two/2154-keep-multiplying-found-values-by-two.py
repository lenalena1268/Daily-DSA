class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:
        for i in nums:
            if original in nums:
                original = original * 2

        return original
           
        