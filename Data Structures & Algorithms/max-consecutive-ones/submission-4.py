class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = 0
        curr_max = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                curr_max += 1
                if curr_max > max_ones:
                    max_ones = curr_max
            else:
                curr_max = 0
        return max_ones
