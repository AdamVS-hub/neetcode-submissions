class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        records = {}
        for i in range(0, len(nums)):
            num = nums[i]
            if records.get(num, -1) == -1:
                records[num] = 1
            else:
                return True
        return False