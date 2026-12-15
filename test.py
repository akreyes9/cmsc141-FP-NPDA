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

# ---------- a^n b^n machine ----------
q0, q1, q2 = State("q0"), State("q1"), State("q2")
q0.setNext({("a", "Z"): [(q0, "AZ")], ("a", "A"): [(q0, "AA")], ("b", "A"): [(q1, "")]})
q1.setNext({("b", "A"): [(q1, "")], (EPSILON, "Z"): [(q2, "Z")]})
m = NPDA([q0, q1, q2], ["q2"], ["a", "b"], "Z")

print("a^n b^n:")
for string in ["ab", "aabb", "aaabbb", "a", "abb", "ba", "aab", ""]:
    run_string(m, string)

# ---------- even-length palindromes (real nondeterminism) ----------
p0, p1, p2 = State("p0"), State("p1"), State("p2")
p0.setNext({
    ("0", "Z"): [(p0, "0Z")], ("1", "Z"): [(p0, "1Z")],
    ("0", "0"): [(p0, "00")], ("0", "1"): [(p0, "01")],
    ("1", "0"): [(p0, "10")], ("1", "1"): [(p0, "11")],
    (EPSILON, "Z"): [(p1, "Z")], (EPSILON, "0"): [(p1, "0")], (EPSILON, "1"): [(p1, "1")],
})
p1.setNext({("0", "0"): [(p1, "")], ("1", "1"): [(p1, "")], (EPSILON, "Z"): [(p2, "Z")]})
pal = NPDA([p0, p1, p2], ["p2"], ["0", "1"], "Z")

print()
print("even-length palindromes:")
for string in ["", "00", "0110", "1001", "01", "011", "0100"]:
    run_string(pal, string)

# a symbol outside sigma should print Not accept
print()
print("symbol outside sigma:")
run_string(m, "abc")