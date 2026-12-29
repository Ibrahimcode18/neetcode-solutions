class MinStack:

    def __init__(self):
        self.arr = []
        self.min_stack = []

    def push(self, val: int) -> None:
        if self.arr:
            min_val = self.min_stack[-1]
            if val < min_val:
                self.min_stack.append(val)
            else:
                self.min_stack.append(min_val)
        else:
            self.min_stack.append(val)
        self.arr.append(val)

    def pop(self) -> None:
        self.arr.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
