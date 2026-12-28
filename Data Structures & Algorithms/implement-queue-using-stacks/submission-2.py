class MyQueue:

    def __init__(self):
        self.s1 = deque()
        self.s2 = deque()
        
    def push(self, x: int) -> None:
        self.s1.append(x)
    
    def fill(self) -> None:
        if not self.s2:
            if not self.s1:
                raise Exceotion("No element in queue!")
            while self.s1:
                self.s2.append(self.s1.pop())

    def pop(self) -> int:
        self.fill()
        
        return self.s2.pop()
        
        
    def peek(self) -> int:
        self.fill()

        return self.s2[-1]
        

    def empty(self) -> bool:
        return not self.s2 and not self.s1
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()