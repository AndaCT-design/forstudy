MAX = 50
queueArr = [0] * MAX
rear = -1
front = -1

# ฟังก์ชันสำหรับเพิ่มข้อมูลใน Queue
def insert():
    global rear, front
    if rear == MAX - 1:
        print("\nQueue Overflow")
        return
    else:
        if front == -1:
            front = 0 # ถ้า Queue ว่าง ให้ตั้งค่า front เป็น 0
        addedItem = int(input("\nInput the element for adding in queue: ")) # รับค่าจากผู้ใช้
        rear = rear + 1
        queueArr[rear] = addedItem

# ฟังก์ชันสำหรับลบข้อมูลจาก Queue
def del_item():
    global front, rear
    if front == -1 or front > rear:
        print("\nQueue Underflow")
        return
    else:
        print("\nElement deleted from queue is:", queueArr[front])
        front = front + 1

# ฟังก์ชันสำหรับแสดงข้อมูลใน Queue
def display():
    if front == -1 or front > rear:
        print("\nQueue is empty")
        return
    else:
        print("\nQueue is: ")
        for i in range(front, rear + 1):
            print(queueArr[i], end=" ")
        print()

# เมนูหลัก
def main():
    while True:
        print("\nQueue Using Array Menu:")
        print("\n1. Insert")
        print("2. Delete")
        print("3. Display")
        print("4. Quit")
        choice = int(input("\nEnter your choice: "))
        if choice == 1:
            insert() # เรียกฟังก์ชัน insert
        elif choice == 2:
            del_item() # เรียกฟังก์ชัน del
        elif choice == 3:
            display() # เรียกฟังก์ชัน display
        elif choice == 4:
            print("Exiting program...")
            break # ออกจากโปรแกรม
        else:
            print("\nWrong choice")

# เรียกใช้เมนูหลัก
if __name__ == "__main__":
    main()