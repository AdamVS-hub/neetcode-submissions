class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        records = {}
        for i in range(0, len(nums)):
            rem = target - nums[i]
            index = records.get(rem, -1)
            if index == -1:
                records[nums[i]] = i
            else:
                return [index, i]
