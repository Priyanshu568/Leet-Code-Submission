class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        res = float('inf')
        for i in range (len(nums)-2):
            if i > 0 and nums [i] == nums [i - 1]:
                continue
            left = i + 1
            right = len(nums) -1 
            while left < right:
                current_nums = nums[i] + nums[left] + nums [right]
                if abs(current_nums - target) < abs(res - target):
                    res = current_nums
                if current_nums > target:
                    right -= 1
                elif current_nums < target:
                    left += 1
                else:
                    return current_nums
        return res
       