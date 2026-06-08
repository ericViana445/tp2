class AVLNode:
    """No usado pela arvore AVL."""

    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """Arvore AVL com insercao, busca, remocao e rotacoes manuais."""

    def __init__(self):
        self.root = None

    def height(self, node):
        return node.height if node else 0

    def _update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def _balance_factor(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def _rotate_right(self, y):
        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x):
        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        self._update_height(x)
        self._update_height(y)
        return y

    def _rebalance(self, node):
        self._update_height(node)
        balance = self._balance_factor(node)

        if balance > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        if balance < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return AVLNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        return self._rebalance(node)

    def search(self, key):
        current = self.root
        while current:
            if key == current.key:
                return True
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return False

    def remove(self, key):
        self.root, removed = self._remove(self.root, key)
        return removed

    def _remove(self, node, key):
        if node is None:
            return None, False

        removed = False
        if key < node.key:
            node.left, removed = self._remove(node.left, key)
        elif key > node.key:
            node.right, removed = self._remove(node.right, key)
        else:
            removed = True
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True

            successor = self._min_value_node(node.right)
            node.key = successor.key
            node.right, _ = self._remove(node.right, successor.key)

        if node is None:
            return None, removed

        return self._rebalance(node), removed

    def _min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current
