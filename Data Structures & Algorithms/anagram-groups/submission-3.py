class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}
        for w in strs:
            w_dash = "".join(sorted(w)) 
            if w_dash in m:
                m[w_dash].append(w)
            else:
                m[w_dash] = [w]
        
        ans = []
        for key,value in m.items():
            ans.append(value)
        return ans