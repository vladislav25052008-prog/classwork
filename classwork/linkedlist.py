class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_first(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def print_list(self):
        current = self.head
        items = []
        while current:
            items.append(str(current.data))
            current = current.next
        print(" -> ".join(items) + " -> none")


    def count(self):
        total = 0
        current = self.head
        while current:
            total += 1
            current = current.next
        return total


students = LinkedList()
students.add_first("anna")
students.add_first("max")
students.add_first("oleg")
students.add_first("vanyok")

students.print_list()
print(students.count())




class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class BrowserHistory:
    def __init__(self):
        self.head = None
        self.current = None

    def visit(self, page):
        new_node = Node(page)
        if self.current is None:
            self.head = new_node
        else:
            if self.current.next:
                self.current.next.prev = None
            self.current.next = new_node
            new_node.prev = self.current
        self.current = new_node
        print(f"opened: {page}")

    def back(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            print(f"back -> {self.current.data}")
        else:
            print("back impossible: it's first page")

    def forward(self):
        if self.current and self.current.next:
            self.current = self.current.next
            print(f"forward -> {self.current.data}")
        else:
            print("forward impossible: that's a last page")

    def show_current(self):
        if self.current:
            print(f"current page: {self.current.data}")
        else:
            print("history is empty")

    def print_history(self):
        items = []
        node = self.head
        while node:
            if node is self.current:
                items.append(f"[{node.data}]")
            else:
                items.append(node.data)
            node = node.next
        print("history: None <- " + " <-> ".join(items) + " -> None")


history = BrowserHistory()
history.visit("google.com")
history.visit("youtube.com")
history.visit("wikipedia.org")
history.visit("github.com")
history.print_history()
print()
history.back()
history.back()
history.show_current()
history.print_history()
print()
history.forward()
history.print_history()
print()
history.visit("mystat.itstep.org")
history.print_history()
history.forward()
print()
history.back()
history.back()
history.back()
history.back()
history.print_history()



class Node:
    def __init__(self, data):
        self.data, self.prev, self.next = data, None, None


class DoublyLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, data):
        node = Node(data)
        if self.tail:
            node.prev, self.tail.next = self.tail, node
        else:
            self.head = node
        self.tail = node

    def find(self, data):
        curr = self.head
        while curr and curr.data != data:
            curr = curr.next
        return curr

    def remove(self, data):
        node = self.find(data)
        if not node:
            return False
        if node.prev: node.prev.next = node.next
        else: self.head = node.next
        if node.next: node.next.prev = node.prev
        else: self.tail = node.prev
        return True

    def replace(self, old, new):
        node = self.find(old)
        if node:
            node.data = new
        return node is not None

    def show(self):
        items, curr = [], self.head
        while curr:
            items.append(curr.data)
            curr = curr.next
        print("None <- " + " <-> ".join(items) + " -> None" if items else "list is empty")


MENU = """
1. add element to list
2. del element from list
3. show list info
4. check if the value already in list
5. replace existed value in list
0. exit"""

lst = DoublyLinkedList()
print("enter row(empty row - end input:")
while line := input("> "):
    lst.append(line)

while True:
    print(MENU)
    choice = input("your choice: ").strip()
    if choice == "1":
        lst.append(input("enter value: "))
        print("added")
    elif choice == "2":
        print("deleted" if lst.remove(input("which value you want to delete next: ")) else "those values didn't exist")
    elif choice == "3":
        lst.show()
    elif choice == "4":
        print("value is in list" if lst.find(input("what value to search: ")) else "value not found in list")
    elif choice == "5":
        old, new = input("which value you want to replace: "), input("for what value: ")
        print("replaced" if lst.replace(old, new) else "dont have any value")
    elif choice == "0":
        print("bye bye!")
        break
    else:
        print("incorrect choice, try again")
