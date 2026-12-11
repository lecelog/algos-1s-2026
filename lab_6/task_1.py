class HashTable:
    def __init__(self):
        self.size = 2 ** 20
        self.keys = [None] * self.size
        self.DELETED = object()

    def _hash(self, key):
        return (key * 2654435761) % self.size

    def add(self, key):
        idx = self._hash(key)
        first_deleted = -1

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return

            if self.keys[idx] is self.DELETED and first_deleted == -1:
                first_deleted = idx

            idx = (idx + 1) % self.size

        if first_deleted != -1:
            idx = first_deleted

        self.keys[idx] = key

    def _find(self, key):
        idx = self._hash(key)

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return idx

            idx = (idx + 1) % self.size

        return -1

    def remove(self, key):
        idx = self._find(key)

        if idx != -1:
            self.keys[idx] = self.DELETED

    def contains(self, key):
        return self._find(key) != -1


def main():
    filename = 'input_task1_ex5'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        ht = HashTable()

        for _ in range(n):
            operation, x = fi.readline().split()
            x = int(x)

            if operation == 'A':
                ht.add(x)
            elif operation == 'D':
                ht.remove(x)
            elif operation == '?':
                print('Y' if ht.contains(x) else 'N')


if __name__ == '__main__':
    main()