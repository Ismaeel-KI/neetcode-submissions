class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        h_set = set(nums)
        longest = 0

        for num in h_set:
            if num - 1 not in h_set:
                count = 1
                curr = num

                while curr + 1 in h_set:
                    count += 1
                    curr += 1
                
                longest = max(longest, count)
        
        return longest