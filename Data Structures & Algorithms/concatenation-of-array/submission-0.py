class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        s = len(nums)
        ans_s = 2*s
        ans = [0]*ans_s

        for i in range(ans_s):
            ans[i] = nums[i%s]
        return ans
