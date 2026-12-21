class MyHashMap:

    def __init__(self):
        self.capacity = 1000
        self.buckets: list[list[tuple[int , int]]] = [
            [] for _ in range(self.capacity)
        ]
        

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[key % self.capacity]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))

        

    def get(self, key: int) -> int:
        bucket = self.buckets[key % self.capacity]

        for k, v in bucket:
            if k == key:
                return v

        return -1
        

    def remove(self, key: int) -> None:
        bucket = self.buckets[key % self.capacity]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return


    


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)