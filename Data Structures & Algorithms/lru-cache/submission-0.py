class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru = []
        self.vault = {}

    def get(self, key: int) -> int:
        if key not in self.vault:
            return -1

        self.lru.remove(key)
        self.lru.append(key)

        return self.vault[key]

    def put(self, key: int, value: int) -> None:

        if key in self.vault:
            self.lru.remove(key)

        elif len(self.vault) >= self.capacity:
            old = self.lru.pop(0)
            del self.vault[old]

        self.lru.append(key)
        self.vault[key] = value
