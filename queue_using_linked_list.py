# Class for the structure of a Node in the linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Class for the queue using a linked list
class QueueUsingLinkedList:
    def __init__(self):
        self.front = None
        self.rear = None

    # Method for enqueue (add data)
    def enqueue(self, value):
        new_node = Node(value)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node
        print(f"Enqueued: {value}")

    # Method for dequeue (remove data)
    def dequeue(self):
        if self.front is None:
            print("Queue is empty. Cannot dequeue.")
            return -1
        value = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        print(f"Dequeued: {value}")
        return value

    # Method for displaying the queue
    def display(self):
        if self.front is None:
            print("Queue is empty.")
            return
        temp = self.front
        print("Queue:", end=" ")
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()

# Main function
def main():
    queue = QueueUsingLinkedList()
    while True:
        print("\nQueue Menu:")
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
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a valid option.")

if __name__ == "__main__":
    main()