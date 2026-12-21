class MyHashSet:

    def __init__(self):
        self.capacity = 1000
        self.buckets = [[] for _ in range(self.capacity)]
        

    def add(self, key: int) -> None:
        if not self.contains(key):
            self.buckets[self._hash(key)].append(key)

    def remove(self, key: int) -> None:
        if key in self.buckets[self._hash(key)]:
            self.buckets[self._hash(key)].remove(key)
        

    def contains(self, key: int) -> bool:
        for i in self.buckets[self._hash(key)]:
            if i == key:
                return True
        return False

    def _hash(self , key : int) -> int:
        return key % self.capacity
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)