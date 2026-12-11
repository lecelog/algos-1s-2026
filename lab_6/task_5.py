class HashTable:
    def __init__(self):
        self.size = 2 ** 10
        self.keys = [None] * self.size
        self.values = [0] * self.size
        self.count = 0

    def _hash(self, key):
        h = 0

        for char in key:
            h = (h * 31 + ord(char)) % self.size

        return h

    def _insert(self, key, value):
        idx = self._hash(key)

        while self.keys[idx] is not None:
            idx = (idx + 1) % self.size

        self.keys[idx] = key
        self.values[idx] = value
        self.count += 1

    def _find(self, key):
        idx = self._hash(key)

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return idx

            idx = (idx + 1) % self.size

        return -1

    def _resize(self):
        old_keys = self.keys
        old_values = self.values

        self.size *= 2
        self.keys = [None] * self.size
        self.values = [0] * self.size
        self.count = 0

        for i in range(len(old_keys)):
            if old_keys[i] is not None:
                self._insert(old_keys[i], old_values[i])

    def add(self, key, value):
        idx = self._find(key)

        if idx != -1:
            self.values[idx] += value
            return

        if self.count * 10 >= self.size * 7:
            self._resize()

        self._insert(key, value)


def main():
    ht = HashTable()

    filename = 'input_task5_ex4'

    with open(filename, 'r', encoding='utf-8') as fi:
        for line in fi:
            name, votes = line.split()
            ht.add(name, int(votes))

    results = []

    for i in range(ht.size):
        if ht.keys[i] is not None:
            results.append((ht.keys[i], ht.values[i]))

    results.sort()

    for name, votes in results:
        print(name, votes)


if __name__ == '__main__':
    main()