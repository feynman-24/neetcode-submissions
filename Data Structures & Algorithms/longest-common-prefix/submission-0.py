class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = strs[0]
        for s in strs[1:]:
            j = 0
            while j < min(len(ans),len(s)):
                if ans[j] != s[j]:
                    break
                j += 1
            ans = ans[:j]
        return ans
            