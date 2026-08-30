class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for num in nums:
            idk = abs(num) - 1
            if nums[idk] < 0:
                return abs(num)
            nums[idk] *= -1
        
        return -1