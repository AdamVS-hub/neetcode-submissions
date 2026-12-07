class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        records = {}
        for i in range(0, len(nums)):
            if nums[i] in records:
                return [records[nums[i]], i]
            diff = target - nums[i]
            records[diff] = i