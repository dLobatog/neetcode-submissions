class MyHashMap:

    def __init__(self):
        self.capacity = 1009
        self.buckets = [[] for _ in range(self.capacity)]

    def find(self, key):
        bucket = self.buckets[hash(key) % self.capacity]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                return bucket, i

        return bucket, -1

    def put(self, key: int, value: int) -> None:
        bucket, i = self.find(key)

        if i == -1:
            bucket.append((key, value))
        else:
            bucket[i] = (key, value)

    def get(self, key: int) -> int:
        bucket, i = self.find(key)
        return -1 if i == -1 else bucket[i][1]

    def remove(self, key: int) -> None:
        bucket, i = self.find(key)

        if i != -1:
            bucket.pop(i)