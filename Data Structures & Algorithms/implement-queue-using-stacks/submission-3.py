class MyQueue:

    def __init__(self):
        self.in_stack  = []
        self.out_stack = []

    # push (1) - [1], reverse [1] #  reverse
    # push (2) - [1, 2],  [2] +  reverse [1] -> [2,1]
    # push (3) - [2, 1],  [3] + [2,1] (no reverse)
    # push (4) - [3,2,1], [4] +
    def push(self, x: int) -> None:
        self.in_stack.append(x)
        
    def pop(self) -> int:
        # pop all from in_stack into out_stack
        if len(self.out_stack) == 0:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack.pop()
        
    def peek(self) -> int:
        if len(self.out_stack) == 0:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack[-1]
        

    def empty(self) -> bool:
        return len(self.in_stack) == 0 and len(self.out_stack) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()