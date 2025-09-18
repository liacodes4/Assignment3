# Import the Node class you created in node.py
from node import Node

# Implement your Queue class here
class Queue:
    # Delete the following line and implement your Queue class
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:  # queue is empty
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            return None
        dequeued = self.front
        self.front = self.front.next
        if self.front is None:  # queue became empty
            self.rear = None
        return dequeued.data

    def peek(self):
        return self.front.data if self.front else None

    def is_empty(self):
        return self.front is None

    def display(self):
        customers = []
        current = self.front
        while current:
            customers.append(current.data)
            current = current.next
        return customers
    


def run_help_desk():
    # Create an instance of the Queue class
    help_desk = Queue()

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            # Add the customer to the queue
            help_desk.enqueue(name)
            print(f"{name} added to the queue.")

        elif choice == "2":
            # Help the next customer in the queue
            customer = help_desk.dequeue()
            if customer:
                print(f"Helping {customer}...")
            else:
                print("No customers in the queue.")

        elif choice == "3":
            # Peek at the next customer in the queue
            customer = help_desk.peek()
            if customer:
                print(f"Next customer: {customer}")
            else:
                print("No customers in the queue.")

        elif choice == "4":
            # Print all customers in the queue
            print("\nWaiting customers:")
            customers = help_desk.display()
            if customers:
                for c in customers:
                    print(f"- {c}")
            else:
                print("No customers waiting.")

        elif choice == "5":
            print("Exiting Help Desk System.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    run_help_desk()
