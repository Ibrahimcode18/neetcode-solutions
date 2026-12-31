class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for x in strs:
            count = [0] * 26
        
            for y in x:
                pos = ord(y) - ord('a')
                count[pos] += 1
                
            if tuple(count) in ans:
                ans[tuple(count)].append(x)
            else:
                ans[tuple(count)] = [x]
            
            res = []
        for x in ans:
            res.append(ans[x])
            
        return res
            

