# Клас вузла дерева
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1  # Для AVL-дерева

# Функція для знаходження суми всіх значень
def sum_tree(node):
    if node is None:
        return 0  # Порожнє дерево має суму 0
    # Сума = значення поточного вузла + сума лівого + сума правого
    return node.key + sum_tree(node.left) + sum_tree(node.right)

# --- Приклад використання ---
root = Node(10)
root.left = Node(5)
root.right = Node(20)
root.left.left = Node(2)
root.right.right = Node(30)

print("Сума всіх значень в дереві:", sum_tree(root))