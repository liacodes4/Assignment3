# Implement your Node class here
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None



#Design Memo
#A stack is the right choice for undo/redo because it works in a last-in, first-out order. 
# That means the most recent action is always the first one that gets undone, which is exactly how undo should behave. 
# When you redo, you just move that action back, so the stack naturally fits the way these actions happen.

#A queue is better for the help desk because it works in a first-in, first-out order. 
# The first customer who asks for help should be the first one to be served, and then the next, and so on. 
# This matches how a real waiting line works, so a queue is the fair way to handle customer requests.

#My stack and queue are different from Python’s built-in lists because I made them with nodes and pointers instead of using a dynamic array. 
# That means adding or removing items from the front or back is always fast in my version, while Python lists can slow down if you remove things from the front (since everything has to shift). 
# By building my own, I get to see how the data is linked together, instead of just relying on Python’s built-in shortcuts.