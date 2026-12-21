class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        maxLen = min(len(s) for s in strs)

        for i in range(maxLen +1):

            pref = strs[0][:i]

            for j in strs:
                if j[:i] != pref:
                    return pref[:-1]
        
        return strs[0][0:maxLen]

        