class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set= set(nums)
        longest = 0
        for nums in num_set:
            if ( nums - 1) not in num_set:
                current_num = nums
                current_streak = 1
                while current_num + 1 in num_set:
                    current_num += 1
                    current_streak += 1
                longest = max(longest, current_streak)
        return longest

        