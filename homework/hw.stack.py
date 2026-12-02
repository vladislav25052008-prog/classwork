
import heapq
import time
from collections import deque
from datetime import datetime


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)




def truck_unload():
    print(". unloading the truck")

    truck = Stack()
    for i in range(1, 6):
        truck.push("box " + str(i))

    while not truck.is_empty():
        print("unloaded:", truck.pop())

    print("the truck is empty")
    print()


#2

def reverse_with_stack(text):
    stack = Stack()
    for char in text:
        stack.push(char)

    reversed_text = ""
    while not stack.is_empty():
        reversed_text += stack.pop()
    return reversed_text


def is_palindrome(word):
    word = word.lower().replace(" ", "")
    return word == reverse_with_stack(word)


def text_reverser():
    print("task 2. text reverser")

    text = input("enter any text: ")
    print("result:", reverse_with_stack(text))

    # extra: palindrome check
    word = input("enter a word to check for a palindrome: ").strip()
    if is_palindrome(word):
        print(word, "→ palindrome")
    else:
        print(word, "→ not a palindrome")
    print()



class Request:
    def __init__(self, user, text, priority):
        self.user = user
        self.text = text
        self.priority = priority
        self.sent_at = datetime.now()


class Client:
    def __init__(self, name, priority):
        self.name = name
        self.priority = priority

    def send_request(self, server, text):
        request = Request(self.name, text, self.priority)
        server.receive(request)


class Server:
    def __init__(self):
        self.queue = []
        self.counter = 0
        self.statistics = deque()

    def receive(self, request):
        heapq.heappush(self.queue, (request.priority, self.counter, request))
        self.counter += 1
        print("received: '" + request.text + "' from " + request.user
              + " (priority " + str(request.priority) + ")")

    def show_queue(self):
        print("current queue (in serving order):")
        if not self.queue:
            print("  the queue is empty")
            return
        for priority, _, request in sorted(self.queue):
            print("  [" + str(priority) + "] " + request.user + ": " + request.text)

    def process_next(self):
        if not self.queue:
            print("no requests to process")
            return None
        priority, _, request = heapq.heappop(self.queue)
        processed_at = datetime.now()
        self.statistics.append((request.user, processed_at))
        print("processed: '" + request.text + "' from " + request.user
              + " (priority " + str(priority) + ") at "
              + processed_at.strftime("%H:%M:%S"))
        return request

    def process_all(self):
        while self.queue:
            self.process_next()
            time.sleep(0.5)

    def show_statistics(self):
        print("request statistics:")
        if not self.statistics:
            print("  no statistics yet")
            return
        for number, (user, moment) in enumerate(self.statistics, start=1):
            print("  " + str(number) + ". user: " + user
                  + ", time: " + moment.strftime("%Y-%m-%d %H:%M:%S"))

        print("requests per user:")
        counts = {}
        for user, _ in self.statistics:
            counts[user] = counts.get(user, 0) + 1
        for user, total in counts.items():
            print("  " + user + ": " + str(total))


def server_req():
    print(" server request queue")

    server = Server()

    admin = Client("admin", 1)
    manager = Client("manager", 2)
    user_anna = Client("anna", 3)
    user_max = Client("max", 3)

    user_anna.send_request(server, "open main page")
    user_max.send_request(server, "download file")
    manager.send_request(server, "get sales report")
    admin.send_request(server, "restart service")
    user_anna.send_request(server, "update profile")
    manager.send_request(server, "export data")

    print()
    server.show_queue()
    print()
    server.process_all()
    print()
    server.show_statistics()
    print()


truck_unload()
text_reverser()
server_req()