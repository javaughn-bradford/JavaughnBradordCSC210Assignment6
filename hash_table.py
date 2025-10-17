# hash_table.py
#javaughn Bradord 
from random import randint

class HashTable:
    MAX_LOAD_FACTOR = 0.7
    GROWTH_FACTOR = 2

    def __init__(self, slots=10):
        self.slots = slots
        self.num_items = 0
        self.backing_store = [[] for _ in range(slots)]

    def _hash(self, key):
        """Return the hash index for a given key."""
        return hash(key) % self.slots

    def insert(self, key, value):
        """Insert or update a key-value pair."""
        index = self._hash(key)
        chain = self.backing_store[index]

        for pair in chain:
            if pair[0] == key:
                pair[1] = value
                return
        chain.append([key, value])
        self.num_items += 1

        if self.num_items / self.slots > self.MAX_LOAD_FACTOR:
            self._resize()

    def get(self, key):
        """Return the value for the key, or None if not found."""
        index = self._hash(key)
        chain = self.backing_store[index]
        for k, v in chain:
            if k == key:
                return v
        return None
        
    def remove(self, key):
        """Remove the key-value pair, return True if successful or False if not found."""
        index = self._hash(key)
        chain = self.backing_store[index]

        for i, (k, v) in enumerate(chain):
            if k == key:
                del chain[i]
                self.num_items -= 1
                return True  
        return False  

    def _resize(self):
        """Resize the hash table when load factor exceeded."""
        old_store = self.backing_store
        self.slots *= self.GROWTH_FACTOR
        self.backing_store = [[] for _ in range(self.slots)]
        self.num_items = 0

        for chain in old_store:
            for key, value in chain:
                self.insert(key, value)

    def __str__(self):
        """Return string representation of the hash table."""
        return str(self.backing_store)
