class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        if not arr:
            return arr
        
        right_max = arr[-1]
        arr[-1] = -1

        for i in range(len(arr) - 2, -1, -1):
            curr_element = arr[i]
            arr[i] = right_max

            if curr_element > right_max:
                right_max = curr_element
        
        return arr
