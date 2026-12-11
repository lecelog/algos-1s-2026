class PhoneBook:
    def __init__(self):
        self.size = 2 ** 18
        self.keys = [None] * self.size
        self.values = [None] * self.size
        self.DELETED = object()

    def _hash(self, key):
        return (key * 2654435761) % self.size

    def add(self, key, value):
        idx = self._hash(key)
        first_deleted = -1

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.values[idx] = value
                return

            if self.keys[idx] is self.DELETED and first_deleted == -1:
                first_deleted = idx

            idx = (idx + 1) % self.size

        if first_deleted != -1:
            idx = first_deleted

        self.keys[idx] = key
        self.values[idx] = value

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
            self.values[idx] = None

    def find(self, key):
        idx = self._find(key)

        if idx != -1:
            return self.values[idx]

        return 'not found'


def main():
    filename = 'input_task2_ex5'

    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        phone_book = PhoneBook()
        results = []

        for _ in range(n):
            command = fi.readline().split()

            if command[0] == 'add':
                number = int(command[1])
                name = command[2]
                phone_book.add(number, name)

            elif command[0] == 'del':
                number = int(command[1])
                phone_book.remove(number)

            elif command[0] == 'find':
                number = int(command[1])
                results.append(phone_book.find(number))

    print(*results, sep='\n')


if __name__ == '__main__':
    main()