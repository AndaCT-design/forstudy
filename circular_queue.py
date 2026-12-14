class CircularQueueUsingArray:
    def __init__(self, size):
        self.maxSize = size
        self.queue = [0] * self.maxSize
        self.front = -1
        self.rear = -1

    # Check if the queue is full
    def isFull(self):
        return (self.rear + 1) % self.maxSize == self.front

    # Check if the queue is empty
    def isEmpty(self):
        return self.front == -1

    # Add an element to the queue
    def enqueue(self, value):
        if self.isFull():
            print("Queue is full!")
        else:
            if self.front == -1: # First element
                self.front = 0
            self.rear = (self.rear + 1) % self.maxSize
            self.queue[self.rear] = value
            print(f"Enqueued: {value}")

    # Remove an element from the queue
    def dequeue(self):
        if self.isEmpty():
            print("Queue is empty!")
        else:
            print(f"Dequeued: {self.queue[self.front]}")
            if self.front == self.rear: # Queue becomes empty
                self.front = self.rear = -1
            else:
                self.front = (self.front + 1) % self.maxSize

    # Display the elements of the queue
    def display(self):
        if self.isEmpty():
            print("Queue is empty!")
        else:
            print("Queue:", end=" ")
            i = self.front
            while i != self.rear:
                print(self.queue[i], end=" ")
                i = (i + 1) % self.maxSize
            print(self.queue[self.rear])

# Main function to drive the program
def main():
    size = int(input("Enter the size of the circular queue: "))
    queue = CircularQueueUsingArray(size)
    while True:
        print("\nMenu:")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Display")
        print("4. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            value = int(input("Enter value to enqueue: "))
            queue.enqueue(value)
        elif choice == 2:
            queue.dequeue()
        elif choice == 3:
            queue.display()
        elif choice == 4:
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()