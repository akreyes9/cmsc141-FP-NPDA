# Aleighia
# State class: holds the state name and its transition row, where next maps (symbol, stack_top) to a list of (next State, symbols_to_push).

EPSILON = ""  # symbol used for epsilon transitions

class State:
    def __init__(self, name):
        self.name = name  # name of the state
        self.next = {}    # {(symbol, stack_top): [(State, symbols_to_push), ...]}

    # returns the list of (next State, symbols_to_push), or [] if none
    def delta(self, symbol, stack_top):
        if (symbol, stack_top) in self.next:
            return self.next[(symbol, stack_top)]
        return []

    # sets the next states and stack operations for this state
    def setNext(self, transitions):
        # go through every key in the dictionary that was passed in
        for key in transitions:
            # create an empty list for this key if it's new
            if key not in self.next:
                self.next[key] = []

            # add each (State, push) pair to this key's list
            for pair in transitions[key]:
                self.next[key].append(pair)