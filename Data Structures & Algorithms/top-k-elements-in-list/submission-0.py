class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        records = {}
        for i in nums:
            records[i] = records.get(i, 0) + 1
        sorted_list = sorted(records, key=records.get, reverse=True)
        return sorted_list[:k]
        