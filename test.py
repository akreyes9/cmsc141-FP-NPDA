# Aleighia
# Runs strings through the machines and prints Accept or Not accept. Also the template for defense day.

from state import State, EPSILON
from npda import NPDA

SHOW_TRACE = True

# runs one string through the machine, prints each step if SHOW_TRACE is on, then Accept or Not accept
def run_string(machine, string):
    print("Input '" + string + "':")
    if SHOW_TRACE:
        result = machine.DeltaHat(string, print)
    else:
        result = machine.DeltaHat(string)
    if result:
        print("Accept")
    else:
        print("Not accept")
    print()

# ---------- palindrome machine ----------
p0, p1, pf = State("p0"), State("p1"), State("pf")

# p0: first half of the string
p0.setNext({
    # (symbol, stack top): [(next state, what to push), ...]
    # first symbol: stack it, or guess the string has odd length and it's the middle
    ("0", "Z"): [(p0, "XZ"),   # keep stacking
                 (p1, "Z")],   # guess: odd length, this 0 is the middle
    ("1", "Z"): [(p0, "YZ"),
                 (p1, "Z")],

    # later symbols: keep stacking, or guess where the second half starts
    ("0", "X"): [(p0, "XX"),   # keep stacking
                 (p1, "X"),    # guess: odd length, this 0 is the middle
                 (p1, "")],    # guess: even length, this 0 starts the second half, pop X
    ("0", "Y"): [(p0, "XY"),
                 (p1, "Y")],   # guess: odd length, this 0 is the middle
    ("1", "X"): [(p0, "YX"),
                 (p1, "X")],   # guess: odd length, this 1 is the middle
    ("1", "Y"): [(p0, "YY"),
                 (p1, "Y"),    # guess: odd length, this 1 is the middle
                 (p1, "")],    # guess: even length, this 1 starts the second half, pop Y
})

# p1: second half, match in reverse
p1.setNext({
    ("0", "X"): [(p1, "")],        # 0 matches X, pop
    ("1", "Y"): [(p1, "")],        # 1 matches Y, pop
    (EPSILON, "Z"): [(pf, "Z")],   # all matched, go to the final state
})

pal = NPDA([p0, p1, pf], ["pf"], ["0", "1"], "Z")

print()
for string in ["", "00", "0110", "1001", "0", "010", "10101", "01", "011", "0100"]:
    run_string(pal, string)

