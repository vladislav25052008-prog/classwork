
#1

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


def nodelist1():
    print(" chain of cities")

    kyiv = Node("kyiv")
    lviv = Node("lviv")
    odesa = Node("odesa")
    kharkiv = Node("kharkiv")

    kyiv.next = lviv
    lviv.next = odesa
    odesa.next = kharkiv

    print("first city:", kyiv.value)
    print("second city:", kyiv.next.value)
    print("third city:", kyiv.next.next.value)
    print("fourth city:", kyiv.next.next.next.value)
    print()


#2.

def nodelist2():
    print("walk through the whole list")

    node1 = Node(10)
    node2 = Node(25)
    node3 = Node(40)
    node4 = Node(55)
    node5 = Node(70)

    # 10 → 25 → 40 → 55 → 70 → None
    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node5

    current = node1
    count = 0
    while current is not None:
        print(current.value)
        count += 1
        current = current.next

    print("number of nodes:", count)
    print()




class LinkedList:
    def __init__(self):
        self.head = None

    def add_first(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def add_last(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def show(self):
        current = self.head
        while current is not None:
            print(current.value, end=" → ")
            current = current.next
        print("None")

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def contains(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

# 3

def fav_list():
    print(" list of favorite movies")

    # i think the result will be:
    # titanic → avatar → dune → interstellar → None
    # because add_first() puts every new movie at the start of the list,
    # so the last added movie comes first.

    movies = LinkedList()
    movies.add_first("interstellar")
    movies.add_first("dune")
    movies.add_first("avatar")
    movies.add_first("titanic")

    movies.show()
    print()


#4.

def student_srch():
    print(". student search")

    students = LinkedList()
    for name in ["anna", "maksym", "iryna", "oleksii", "mariia"]:
        students.add_last(name)

    students.show()
    print('students.contains("iryna"):', students.contains("iryna"))
    print('students.contains("denys"):', students.contains("denys"))

    # extra: the user enters a name to search for
    name = input("enter a name to search for: ").strip().lower()
    if students.contains(name):
        print("student", name, "was found")
    else:
        print("student", name, "was not found")
    print()




def playlists():
    print(" playlist")

    playlist = LinkedList()

    print("add at least 5 songs (for example: numb, believer, take on me, zombie, thunder)")
    while playlist.count() < 5:
        song = input("song " + str(playlist.count() + 1) + ": ").strip().lower()
        if song:
            playlist.add_last(song)

    print("playlist:")
    playlist.show()
    print("number of songs:", playlist.count())

    first_song = input("new song for the start: ").strip().lower()
    playlist.add_first(first_song)

    last_song = input("new song for the end: ").strip().lower()
    playlist.add_last(last_song)

    print("updated playlist:")
    playlist.show()
    print("number of songs:", playlist.count())

    song = input("enter a song to search for: ").strip().lower()
    if playlist.contains(song):
        print("song", song, "is in the playlist")
    else:
        print("song", song, "is not in the playlist")
    print()

# 6

class Train:
    def __init__(self):
        self.head = None

    def add_wagon(self, number):
        new_wagon = Node(number)
        if self.head is None:
            self.head = new_wagon
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_wagon

    def show_train(self):
        current = self.head
        while current is not None:
            print("[" + str(current.value) + "]", end=" → ")
            current = current.next
        print("None")

    def count_wagons(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find_wagon(self, number):
        current = self.head
        while current is not None:
            if current.value == number:
                print("wagon", number, "is in the train")
                return True
            current = current.next
        print("wagon", number, "is not in the train")
        return False


def trains():
    print("train")

    train = Train()
    train.add_wagon(1)
    train.add_wagon(2)
    train.add_wagon(3)

    train.show_train()
    print("number of wagons:", train.count_wagons())

    train.add_wagon(4)
    train.add_wagon(5)
    train.show_train()
    print("number of wagons:", train.count_wagons())

    train.find_wagon(3)
    train.find_wagon(10)
    print()


nodelist1()
nodelist2()
fav_list()
student_srch()
playlists()
trains()