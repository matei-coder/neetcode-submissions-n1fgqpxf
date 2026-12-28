class MinStack:

    def __init__(self):
        self.arr : List[int] = []
        self.st = deque()
        
    def push(self, val: int) -> None:

        self.arr.append(val)
       
        if not self.st or self.st[-1] >= val:
            self.st.append(val)

    def pop(self) -> None:

        popped = self.arr.pop()
        if self.st[-1] == popped:
            self.st.pop()
    
    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.st[-1]
        
