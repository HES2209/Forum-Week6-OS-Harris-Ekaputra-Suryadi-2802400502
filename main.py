import threading
import random

# Constants
LOWER_NUM = 1
UPPER_NUM = 10000
BUFFER_SIZE = 100
MAX_COUNT = 10000

# Shared resources
buffer = []
count_produced = 0
count_consumed = 0

lock = threading.Lock()
condition = threading.Condition(lock)

# Files
all_file = open("all.txt", "w")
even_file = open("even.txt", "w")
odd_file = open("odd.txt", "w")


def producer():
    global count_produced

    while count_produced < MAX_COUNT:
        num = random.randint(LOWER_NUM, UPPER_NUM)

        with condition:
            while len(buffer) == BUFFER_SIZE:
                condition.wait()

            buffer.append(num)  # push to stack
            all_file.write(str(num) + "\n")

            count_produced += 1
            condition.notify_all()


def consumer_even():
    global count_consumed

    while True:
        with condition:
            while True:
                if count_consumed >= MAX_COUNT:
                    return

                if len(buffer) > 0 and buffer[-1] % 2 == 0:
                    num = buffer.pop()
                    even_file.write(str(num) + "\n")
                    count_consumed += 1
                    condition.notify_all()
                    break
                else:
                    condition.wait()


def consumer_odd():
    global count_consumed

    while True:
        with condition:
            while True:
                if count_consumed >= MAX_COUNT:
                    return

                if len(buffer) > 0 and buffer[-1] % 2 == 1:
                    num = buffer.pop()
                    odd_file.write(str(num) + "\n")
                    count_consumed += 1
                    condition.notify_all()
                    break
                else:
                    condition.wait()


# Create threads
t_producer = threading.Thread(target=producer)
t_even = threading.Thread(target=consumer_even)
t_odd = threading.Thread(target=consumer_odd)

# Start threads
t_producer.start()
t_even.start()
t_odd.start()

# Wait for completion
t_producer.join()
t_even.join()
t_odd.join()

# Close files
all_file.close()
even_file.close()
odd_file.close()

print("Program finished successfully!")
