from dataclasses import dataclass
from typing import Optional, Iterable, List

@dataclass
class Node:
    key: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None
    height: int = 1  # optional for AVL, not used in sum

def insert_bst(root: Optional[Node], key: int) -> Node:
    """Insert a key into a BST (no balancing)."""
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert_bst(root.left, key)
    else:
        root.right = insert_bst(root.right, key)
    return root

def build_bst(values: Iterable[int]) -> Optional[Node]:
    """Build a BST from an iterable of integers."""
    root: Optional[Node] = None
    for v in values:
        root = insert_bst(root, v)
    return root

def sum_tree_rec(root: Optional[Node]) -> int:
    """Рекурсивно обчислює суму всіх значень у дереві (BST або AVL)."""
    if root is None:
        return 0
    return root.key + sum_tree_rec(root.left) + sum_tree_rec(root.right)

def sum_tree_iter(root: Optional[Node]) -> int:
    """Ітеративно (через стек) обчислює суму всіх значень у дереві."""
    if root is None:
        return 0
    total = 0
    stack: List[Node] = [root]
    while stack:
        node = stack.pop()
        total += node.key
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return total

if __name__ == "__main__":
    # Приклад використання:
    values = [8, 3, 10, 1, 6, 14, 4, 7, 13]
    tree = build_bst(values)
    print("Сума (rec):", sum_tree_rec(tree))   # очікуємо 66
    print("Сума (iter):", sum_tree_iter(tree)) # очікуємо 66
