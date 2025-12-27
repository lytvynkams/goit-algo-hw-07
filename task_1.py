# Клас вузла дерева
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1  # Для AVL-дерева

# Функція знаходження найбільшого значення
def find_max(node):
    if node is None:
        return None  # Дерево пусте
    current = node
    while current.right:  # Ідемо вправо, поки є вузол
        current = current.right
    return current.key

# --- Приклад використання ---
# Створимо просте BST
root = Node(10)
root.left = Node(5)
root.right = Node(20)
root.left.left = Node(2)
root.right.right = Node(30)

print("Найбільше значення в дереві:", find_max(root))