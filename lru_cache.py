# lru_cache.py

class Node:

    def __init__(self, key: str, value:str):
        self.key = key
        self.value = value
        self.previous = None
        self.next = None

class LRU:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self._map = {}
        self._head = Node(-1, '')
        self._tail = Node(-1, '')
        self._head.next = self._tail
        self._tail.previous = self._head

    def _remove(self, key: int):
        node = self._map.pop(key)
        previous_node = node.previous
        node.next.previous = previous_node
        previous_node.next = node.next

    def _add(self, key: int, value: str):
        node = Node(key, value)
        first_node = self._head.next
        self._head.next = node
        node.previous = self._head
        node.next = first_node
        first_node.previous = node
        self._map[key] = node

    def add(self, key: int, value: str) -> None:
        if key in self._map:
            self._remove(key)
        if len(self._map) == self.capacity:
            self._remove(self._tail.previous.key)
        self._add(key, value)

    def get(self, key: int) ->  str:
        if key not in self._map:
            raise RuntimeError('Key: ' + str(key) + ' not available!')
        node = self._map[key]
        self._remove(key)
        self._add(key, node.value)
        return node.value

    def print(self) -> None:
        node = self._head.next
        print_str = ''
        while node.key != -1:
            print_str += '(' + str(node.key) + ', ' + node.value + ') <-> '
            node = node.next
        print(print_str)

def main():
    lru = LRU(5)
    lru.add(1, 'A')
    lru.print()
    lru.add(2, 'B')
    lru.print()
    lru.add(3, 'C')
    lru.print()
    print(lru.get(2))
    lru.print()
    lru.add(4, 'D')
    lru.print()
    lru.add(5, 'E')
    lru.print()
    print(lru.get(3))
    lru.print()
    lru.add(6, 'G')
    lru.print()
    lru.add(7, 'H')
    lru.print()
    lru.add(8, 'I')
    lru.print()
    print(lru.get(5))
    lru.print()

if __name__ == '__main__':
    main()