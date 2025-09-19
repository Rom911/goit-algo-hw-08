from dataclasses import dataclass
from typing import Optional, Iterable

@dataclass
class Node:
    key: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None
    height: int = 1  # optional for AVL

def insert_bst(root: Optional[Node], key: int) -> Node:
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert_bst(root.left, key)
    else:
        root.right = insert_bst(root.right, key)
    return root

def build_bst(values: Iterable[int]) -> Optional[Node]:
    root: Optional[Node] = None
    for v in values:
        root = insert_bst(root, v)
    return root

def find_min_value(root: Optional[Node]) -> int:
    """Ітеративно: мінімум — у крайньому лівому вузлі."""
    if root is None:
        raise ValueError("Дерево порожнє")
    curr = root
    while curr.left is not None:
        curr = curr.left
    return curr.key

# Рекурсивний варіант
def find_min_value_rec(root: Optional[Node]) -> int:
    if root is None:
        raise ValueError("Дерево порожнє")
    return root.key if root.left is None else find_min_value_rec(root.left)

# Приклад запуску:
if __name__ == "__main__":
    values = [8, 3, 10, 1, 6, 14, 4, 7, 13]
    tree = build_bst(values)
    print("Мінімальне значення (iter):", find_min_value(tree))   # 1
    print("Мінімальне значення (rec):", find_min_value_rec(tree))  # 1
