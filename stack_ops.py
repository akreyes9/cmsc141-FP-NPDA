# Aleighia
# Static push and pop helpers that work on the stack passed in.

# pushes the symbols so the first character ends up on top
def push(stack, symbols):
    for symbol in reversed(symbols):
        stack.append(symbol)

# removes and returns the top of the stack
def pop(stack):
    return stack.pop()

# returns the top of the stack without removing it
def peek(stack):
    return stack[-1]