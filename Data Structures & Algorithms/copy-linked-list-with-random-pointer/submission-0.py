class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if not head:
            return None

        hash_map = {}

        node = head

        while node:
            hash_map[node] = Node(node.val)
            node = node.next

        node = head
        while node:
            copy = hash_map[node]

            copy.next = hash_map.get(node.next)
            copy.random = hash_map.get(node.random)

            node = node.next

        return hash_map[head]