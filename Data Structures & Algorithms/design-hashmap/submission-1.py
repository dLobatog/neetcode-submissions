class MyHashMap:

    def __init__(self):
        self.capacity = 1_000_000
        self.buckets = [[] for _ in range(self.capacity)]

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[hash(key) % self.capacity]
        i = 0
        while i < len(bucket) and bucket[i][0] != key:
            i += 1

        if i == len(bucket): # got to the end
            bucket.append((key, value))
        else:
            bucket[i] = (key, value)

 
    def get(self, key: int) -> int:
        bucket = self.buckets[hash(key) % self.capacity]

        i = 0
        while i < len(bucket) and bucket[i][0] != key:
            i += 1

        if i == len(bucket):
            return -1

        return bucket[i][1]
        

    def remove(self, key: int) -> None:
        bucket = self.buckets[hash(key) % self.capacity]

        i = 0
        while i < len(bucket) and bucket[i][0] != key:
            i += 1

        if i < len(bucket):
            bucket.pop(i)

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)