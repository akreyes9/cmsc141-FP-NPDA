# Toney
# Search over configurations (State, position, stack): branches on every valid transition with its own stack copy, using BFS or DFS with an epsilon loop guard.

from collections import deque
from state import EPSILON

def simulate(machine, string, trace=None, limit=100000):
    # Reject immediately if the input contains a symbol outside the machine's alphabet
    if any(symbol not in machine.sigma for symbol in string):
        return False
    
    # Start in the first state with all input unread
    start = (machine.q[0], 0, tuple(machine.stack))
    pending = deque([start])
    seen = {start}
    
    while pending:
        # BFS branching: pop the leftmost configuration, and branch on every valid transition
        state, position, stack = pending.popleft()
        
        # Consume the input and accept if the state is final or the stack is empty
        if position == len(string) and machine.is_accepting(state, stack):
            if trace:
                trace(f"Accept at {state.name}, input exhausted, stack={stack}")
            return True
        
        # Epsilon loop guard: only branch on epsilon if the stack has changed since the last time we branched on epsilon
        symbols = [EPSILON]
        if position < len(string):
            symbols.append(string[position])
        
        for symbol in symbols:
            # Branch on every valid transition from the current state with the current symbol and stack
            for target, updated in state.moves(symbol, stack):
                
                #epsilon is "" and we don't want to consume it, so we don't increment the position
                following = position + len(symbol)
                config = (target, following, updated)
                
                # Trace the transition if requested
                if trace:
                    trace(f"{state.name} {stack} --{symbol or 'ε'}-->"
                          f"{target.name} {updated}, unread={string[following:]!r}")
                
                # skip repeated states to avoid infinite loops, but allow branching on epsilon if the stack has changed    
                if config in seen:
                    continue
                
                # limit the number of configurations to avoid infinite loops
                if len(seen) >= limit:
                    raise RuntimeError("Configuration limit reached. Result is inconclusive.")
                seen.add(config)
                pending.append(config)
                
    # queue empty, no accepting configuration found            
    return False