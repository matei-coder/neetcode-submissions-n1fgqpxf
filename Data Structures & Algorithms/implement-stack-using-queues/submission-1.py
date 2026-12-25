class MyStack:

    def __init__(self):
        self.queue1 : List[int] = []
        self.queue2 : List[int] = []
        
    def push(self, x: int) -> None:
        q =  self.queue1 if len(self.queue1)>len(self.queue2) else self.queue2
        q.append(x)

    def pop(self) -> int:
        q =  self.queue1 if len(self.queue1)>len(self.queue2) else self.queue2
        q2 = self.queue2 if len(self.queue1)>len(self.queue2) else self.queue1

        while len(q)>1:
            q2.append(q.pop(0))
        return q.pop(0)

    def top(self) -> int:
        q =  self.queue1 if len(self.queue1)>len(self.queue2) else self.queue2
        q2 = self.queue2 if len(self.queue1)>len(self.queue2) else self.queue1

        while len(q)>1:
            q2.append(q.pop(0))
        toReturn = q.pop(0)
        q2.append(toReturn)
        return toReturn

        

    def empty(self) -> bool:
        return not self.queue1 and not self.queue2
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()