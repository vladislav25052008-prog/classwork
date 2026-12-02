# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None
#
#     def __str__(self) -> str:
#         return str(self.data)
#
#
# class BinarySearchTree:
#     def __init__(self):
#         self.root = None
#
#     def show_tree(self, node):
#         if node is None:
#             return
#         self.show_tree(node.left)
#         print(node.data, end=" ")
#         self.show_tree(node.right)
#
#     def count_nodes(self, node):
#         if node is None:
#             return 0
#         return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)
#
#     def insert(self, data):
#         new_node = Node(data)
#         if self.root is None:
#             self.root = new_node
#             return True
#
#         current = self.root
#
#         while current:
#             if data < current.data:
#                 if current.left is None:
#                     current.left = new_node
#                     return True
#                 current = current.left
#             elif data > current.data:
#                 if current.right is None:
#                     current.right = new_node
#                     return True
#                 current = current.right
#             else:
#                 return False
#
#     def find_min(self):
#         if self.root is None:
#             return None
#         current = self.root
#         while current.left:
#             current = current.left
#         return current.data
#
#     def find_max(self):
#         if self.root is None:
#             return None
#         current = self.root
#         while current.right:
#             current = current.right
#         return current.data
#
#     def contains(self, data):
#         current = self.root
#         while current:
#             if data == current.data:
#                 return True
#             elif data < current.data:
#                 current = current.left
#             else:
#                 current = current.right
#         return False
#
#     def sum_nodes(self, node):
#         if node is None:
#             return 0
#         return node.data + self.sum_nodes(node.left) + self.sum_nodes(node.right)
#
#
# tree = BinarySearchTree()
# for number in [50, 30, 70, 20, 40, 60, 80]:
#     tree.insert(number)
#
# print(tree.insert(35))
# print(tree.insert(50))
#
# tree.show_tree(tree.root)
# print("\n\n")
# print(tree.count_nodes(tree.root))
#
# print("min:", tree.find_min())
# print("max:", tree.find_max())




class Product:
    def __init__(self, id, name, price, quantity):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self) -> str:
        return f"{self.id}\nName: {self.name}, price: {self.price},count: {self.quantity}"


class Node:
    def __init__(self, product):
        self.product = product
        self.left = None
        self.right = None


class ProductCatalog:
    def __init__(self):
        self.root = None

    def add_product(self, product):
        new_node = Node(product)
        if self.root is None:
            self.root = new_node
            return True

        current = self.root

        while True:
            if product.id < current.product.id:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left
            elif product.id > current.product.id:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right
            else:
                return False

    def find_product(self,product_id:int):
        current = self.root
        while current is not None:
            if product_id == current.product.id:
                return current.product
            elif product_id < current.product.id:
                current = current.left
            else:
                current = current.right
        return None

    def contains(self,product_id:int)->bool:
        return self.find_product(product_id) is not None

    def _inorder(self,node):
        if node is not None:
            self._inorder(node.left)
            print(node.product)
            self._inorder(node.right)

    def show_catalog(self):
        if self.root is None:
            print("No catalog")
            return
        print("--------- Product Catalog ---------")
        self._inorder(self.root)
        print("=" * 38)

    def _count(self, node):
        if node is None:
            return 0
        return 1 + self._count(node.left) + self._count(node.right)

    def count_products(self) -> int:
        return self._count(self.root)

    def update_quantity(self, product_id: int, quantity: int) -> bool:
        if quantity < 0:
            return False
        product = self.find_product(product_id)
        if product is None:
            return False
        product.quantity = quantity
        return True

    def update_price(self, product_id: int, price: float | int) -> bool:
        if price < 0:
            return False
        product = self.find_product(product_id)
        if product is None:
            return False
        product.price = price
        return True


catalog = ProductCatalog()
catalog.add_product(Product(1,"A",2,3))
catalog.add_product(Product(2,"B",3,4))
catalog.add_product(Product(3,"C",4,5))
catalog.add_product(Product(4,"D",5,6))
catalog.add_product(Product(5,"E",6,7))

catalog.show_catalog()