# Toney
# Simulate an NPDA using BFS to explore all possible configurations.
# Each configuration consists of the current state, input position, and stack.

from collections import deque
from state import EPSILON
from stack_ops import push, pop, peek

def simulate(machine, string, trace=None, limit=100000):
    # Reject if the input contains a symbol outside the alphabet
    if any(symbol not in machine.sigma for symbol in string):
        return False

    # Initialize the starting configuration
    # (the stack is stored as a tuple so configurations are hashable;
    #  the last item is the top of the stack)
    start = (machine.q[0], 0, tuple(machine.stack))
    pending = deque([start])
    seen = {start}

    while pending:
        # Retrieve the oldest configuration using BFS
        state, position, stack = pending.popleft()

        # Accept if all input is consumed and the acceptance condition is met
        if position == len(string) and machine.is_accepting(state, stack):
            if trace:
                trace(f"Accept at {state.name}, input exhausted, stack={stack}")
            return True

        # An empty stack has no top symbol, so no transition can be taken
        if not stack:
            continue

        # The transition table is keyed by (symbol, stack_top)
        top = peek(stack)

        # Check epsilon transitions even when the input is exhausted
        symbols = [EPSILON]

        # Include the next input symbol if available
        if position < len(string):
            symbols.append(string[position])

        for symbol in symbols:
            # Explore every valid transition with its own updated stack
            for target, to_push in state.delta(symbol, top):

                # Apply the stack operation on a copy: pop the top, then push
                new_stack = list(stack)
                pop(new_stack)
                push(new_stack, to_push)
                updated = tuple(new_stack)

                # Epsilon consumes no input since its length is zero
                following = position + len(symbol)
                config = (target, following, updated)

                # Display the transition if tracing is enabled
                if trace:
                    trace(f"{state.name} {stack} --{symbol or 'ε'}--> "
                          f"{target.name} {updated}, unread={string[following:]!r}")

                # Skip repeated configurations to prevent epsilon cycles
                if config in seen:
                    continue

                # Limit configurations to handle infinite stack growth
                if len(seen) >= limit:
                    raise RuntimeError("Configuration limit reached. Result is inconclusive.")

                # Mark the configuration as visited and add it to the queue
                seen.add(config)
                pending.append(config)

    # Reject if no accepting configuration is found
    return False