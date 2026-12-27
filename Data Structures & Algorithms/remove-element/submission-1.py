class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        while len(nums) > 0:
            if val in nums:
                nums.remove(val)
            else:
                break
        
        return len(nums)