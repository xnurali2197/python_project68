class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        else:
            return None

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        else:
            return None

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)

class LimitedStack(Stack):
    def __init__(self, max_size):
        super().__init__()
        self.max_size = max_size

    def push(self, item):
        if self.size() < self.max_size:
            super().push(item)
        else:
            raise Exception("Stack is full")

class DynamicStack(Stack):
    def __init__(self, initial_size):
        super().__init__()
        self.initial_size = initial_size

    def push(self, item):
        if self.size() == self.initial_size:
            self.initial_size *= 2
        super().push(item)

class StackIterator:
    def __init__(self, stack):
        self.stack = stack
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.stack.stack):
            item = self.stack.stack[self.index]
            self.index += 1
            return item
        else:
            raise StopIteration

stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print(stack.pop())
print(stack.peek())
print(stack.is_empty())
print(stack.size())

limited_stack = LimitedStack(5)
limited_stack.push(1)
limited_stack.push(2)
limited_stack.push(3)
limited_stack.push(4)
limited_stack.push(5)
try:
    limited_stack.push(6)
except Exception as e:
    print(e)

dynamic_stack = DynamicStack(5)
dynamic_stack.push(1)
dynamic_stack.push(2)
dynamic_stack.push(3)
dynamic_stack.push(4)
dynamic_stack.push(5)
dynamic_stack.push(6)
print(dynamic_stack.size())

stack_iterator = StackIterator(stack)
for item in stack_iterator:
    print(item)