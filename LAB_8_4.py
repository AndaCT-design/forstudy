from collections import deque

def main():
    queue = deque()
    while True:
        print("\n1.เพิ่มลูกค้า 2.เรียกลูกค้า 3.แสดงคิว 0.ออก")
        c = input("เลือก: ")
        if c == "1":
            queue.append(input("ชื่อลูกค้า: "))
        elif c == "2":
            print("เรียก:", queue.popleft() if queue else "ไม่มีคิว")
        elif c == "3":
            print("คิวปัจจุบัน:", list(queue))
        elif c == "0":
            break

main()