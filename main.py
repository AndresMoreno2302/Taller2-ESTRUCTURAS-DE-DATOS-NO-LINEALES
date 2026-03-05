from binary_tree import BinaryTree

tree = BinaryTree()
root = None

numbers = [10, 20, 30, 40, 50, 25]

for n in numbers:
    root = tree.insert(root, n)

print("Recorrido inorder del árbol balanceado:")
tree.inorder(root)