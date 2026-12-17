#problem no 155 - Min Stack

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_value = []
    
    def push(self, value: int) -> None:
        self.stack.append(value)

        if not self.min_value or self.min_value[-1] >= value:
            self.min_value.append(value)

    def pop(self) -> None:
        if self.stack[-1] == self.min_value[-1]:
            self.stack.pop()
            self.min_value.pop()
        else:
            self.stack.pop()
        
    def top(self) -> int:
        return self.stack[-1]
        
    def getMin(self) -> int:
        return self.min_value[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()