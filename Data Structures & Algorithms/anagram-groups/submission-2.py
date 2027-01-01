class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_map = {}

        for x in strs:
            freq_arr = [0 for i in range(26)]

            for y in x:
                n = ord(y) - ord('a')
                freq_arr[n] += 1
            
            if tuple(freq_arr) not in freq_map:
                freq_map[tuple(freq_arr)] = [x]
            else:
                freq_map[tuple(freq_arr)].append(x)

        res = []
        for x in freq_map:
            res.append(freq_map[x])
        return res
