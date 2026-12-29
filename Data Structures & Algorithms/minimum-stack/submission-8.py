class MinStack:

    def __init__(self):
        self.arr = []
        self.min_val = float("inf")

    def push(self, val: int) -> None:
        if self.arr:
            if val < self.min_val:
                self.min_val = val
        else:
            self.min_val = val
        self.arr.append(val)

    def pop(self) -> None:
        self.arr.pop()
        if not self.arr:
            self.min_val = None
        else:
            min_num = float("inf")
            for i in range(len(self.arr)):
                if self.arr[i] < min_num:
                    min_num = self.arr[i]
            self.min_val = min_num

    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.min_val
