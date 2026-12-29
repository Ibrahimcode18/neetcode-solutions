class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []

        for i in range(len(operations)):
            if operations[i] == '+':
                prev_nums = scores[-1] + scores[-2]
                scores.append(prev_nums)
            elif operations[i] == "D":
                last_num = scores[-1]
                scores.append(2 * last_num)
            elif operations[i] == "C":
                scores.pop()
            else:
                scores.append(int(operations[i])) 
        ans = 0
        for x in scores:
            ans += x
        return ans 