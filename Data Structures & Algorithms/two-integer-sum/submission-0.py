class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        n = len(nums)

        for i in range(n):
            p = target - nums[i]
            if p in d:
                return [i,d[p]] if i < d[p] else [d[p],i]
            else:
                d[nums[i]] = i

        return []
