
class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.isEmpty():
            raise IndexError("Pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.isEmpty():
            raise IndexError("Peek from empty stack")
        return self.items[-1]

    def size(self):
        return len(self.items)

    def __str__(self):
        return f"Stack({self.items})"


if __name__ == "__main__":
    s = Stack()
    print("=== Stack Using Array Demo ===")

    while True:
        print("\nChoose operation:")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Size")
        print("5. Is Empty?")
        print("6. Display Stack")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        try:
            if choice == "1":
                val = input("Enter value to push: ")
                s.push(val)
                print("Pushed:", val)

            elif choice == "2":
                print("Popped:", s.pop())

            elif choice == "3":
                print("Top element:", s.peek())

            elif choice == "4":
                print("Size:", s.size())

            elif choice == "5":
                print("Is Empty?", s.isEmpty())

            elif choice == "6":
                print("Stack:", s)

            elif choice == "7":
                print("Exiting...")
                break

            else:
                print("Invalid choice! Please enter 1-7.")

        except Exception as e:
            print("Error:", e)
