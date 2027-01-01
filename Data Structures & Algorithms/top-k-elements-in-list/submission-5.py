class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}
        freq_array = [[] for i in range(1, len(nums) + 1)]
        
        for x in nums:
            freq_map[x] = 1 + freq_map.get(x, 0)
        
        for a,b in freq_map.items():
            freq_array[b-1].append(a)
        
        result = []

        for i in range(len(freq_array)-1, -1, -1):
            for x in freq_array[i]:
                result.append(x)
                if len(result) == k:
                    return result
            
        