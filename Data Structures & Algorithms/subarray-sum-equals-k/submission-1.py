class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        ans =cur_sum= 0
        m = {0:1}
        for i in nums:
            cur_sum += i
            diff = cur_sum - k
            
            ans += m.get(diff,0)

            m[cur_sum] = 1 + m.get(cur_sum,0)

        return ans