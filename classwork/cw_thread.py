print("hello1")
print("hello2")

import threading
import time

print(threading.current_thread())
print(threading.main_thread())


def work():
    print("start")
    time.sleep(3)
    print("end")

thread1 = threading.Thread(target=work)
thread1.start()
thread1.join()

print("END")

def download(filemname):
    print("download", filemname)

thread2 = threading.Thread(target=download, args=("photo.jpg" ,))
thread2.start()
thread2.join()


print("end")
