import random

class HashTableChaining:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.table = [[] for _ in range(capacity)]
        self.p = 109345121
        self.a = random.randint(1, self.p - 1)
        self.b = random.randint(0, self.p - 1)

    def _hash(self, key):
        return ((self.a * hash(key) + self.b) % self.p) % self.capacity

    def _resize(self):
        old = self.table
        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0

        for bucket in old:
            for k, v in bucket:
                self.insert(k, v)

    def insert(self, key, value):
        if self.size / self.capacity > 0.75:
            self._resize()

        idx = self._hash(key)
        bucket = self.table[idx]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.size += 1

    def search(self, key):
        idx = self._hash(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self._hash(key)
        bucket = self.table[idx]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return True
        return False


# -------- DEMO --------
if __name__ == "__main__":
    ht = HashTableChaining()

    ht.insert("Alice", 90)
    ht.insert("Bob", 85)
    ht.insert("Eve", 99)

    print("Bob score:", ht.search("Bob"))

    ht.delete("Bob")
    print("Bob after delete:", ht.search("Bob"))

    for i in range(20):
        ht.insert(f"key{i}", i)

    print("Size:", ht.size, "Capacity:", ht.capacity)
