class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        output = ''

        for i in range(len(strs[0])):
            for s in strs:
                if len(s)==i or strs[0][i] != s[i]:
                    return output
            output += strs[0][i]
        
        return output