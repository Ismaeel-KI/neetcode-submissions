class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        sub = [nums[0]]

        for i in range(len(nums)):
            if nums[i] > sub[-1]:
                sub.append(nums[i])
            else:
                j = 0
                while sub[j] < nums[i]:
                    j += 1
                sub[j] = nums[i]
            
        return len(sub)