# Aleighia
# Verification script: encodes the a^n b^n machine and runs sample strings. Also the template for the defense day problem.

from state import State, EPSILON
from npda import NPDA
from stack_ops import push, pop, peek

# counters for the final summary: tests that matched or didn't match
passed = 0
failed = 0

# compares the actual result to the expected one and prints the outcome
def check(label, actual, expected):
    # "global" lets this function change the counters defined outside it
    global passed, failed
    # the code produced exactly what we expected
    if actual == expected:
        passed += 1
        print("PASS", label)
    # the code produced something different, so show both values to help debugging
    else:
        failed += 1
        print("FAIL", label, "got", actual, "expected", expected)


# ---------- 1. State ----------
# create the three states of the machine: q0 (reading a's), q1 (reading b's), q2 (final)
q0, q1, q2 = State("q0"), State("q1"), State("q2")

# set q0's transition row, where each key is (input symbol, stack top) and each value is a list of (next state, what to push)
q0.setNext({
    # read "a" with Z on top: stay in q0, replace Z with "AZ" (A goes on top of Z)
    ("a", "Z"): [(q0, "AZ")],  # first a
    # read "a" with A on top: stay in q0, replace A with "AA" (one more A on the stack)
    ("a", "A"): [(q0, "AA")],  # more a's
    # read "b" with A on top: move to q1 and push "" (nothing), so the A is popped
    ("b", "A"): [(q1, "")],    # first b
})
# set q1's transition row
q1.setNext({
    # read "b" with A on top: stay in q1 and pop the A (each b cancels one a)
    ("b", "A"): [(q1, "")],            # more b's
    # no input read (EPSILON) with only Z left: move to final state q2 and put Z back
    (EPSILON, "Z"): [(q2, "Z")],       # all matched, go to the final state
})

# looking up an existing key should return the exact list we stored
check("delta existing key", q0.delta("a", "Z"), [(q0, "AZ")])
# looking up a key we never set should return an empty list (meaning "no transition")
check("delta missing key", q0.delta("b", "Z"), [])
# epsilon keys work the same as normal keys, since EPSILON is just the string ""
check("delta epsilon key", q1.delta(EPSILON, "Z"), [(q2, "Z")])

# two options on the same key (nondeterminism)
# add a second option for ("a", "Z"), so q0 now has two possible moves for that key
q0.setNext({("a", "Z"): [(q1, "Z")]})
# setNext should append to the existing list instead of replacing it, so the length should be 2
check("setNext keeps both options", len(q0.delta("a", "Z")), 2)

# rebuild q0 so the machine below is the clean a^n b^n version
# make a fresh q0 with an empty row, throwing away the extra nondeterministic option we just added
q0 = State("q0")
# re-add only the three real a^n b^n transitions (q1 and q2 still work since they don't point back to q0)
q0.setNext({
    ("a", "Z"): [(q0, "AZ")],
    ("a", "A"): [(q0, "AA")],
    ("b", "A"): [(q1, "")],
})

# ---------- 2. stack_ops ----------
# a stack with only Z in it (the list's last item is the top)
s = ["Z"]
# pop should remove and return the top, which is "Z"
check("pop returns the top", pop(s), "Z")
# after popping, the stack should be empty
check("pop leaves the stack empty", s, [])

# push "AZ" onto the empty stack; the first character (A) should end up on top
push(s, "AZ")
# the list is stored bottom to top, so Z is first and A is last (A is on top)
check("push puts first char on top", s, ["Z", "A"])
# peek should return the top item without removing it
check("peek shows the top", peek(s), "A")
# the stack should be unchanged after peek
check("peek does not remove", s, ["Z", "A"])

# pushing an empty string means "push nothing", so the stack should stay the same
push(s, "")
check("push empty string does nothing", s, ["Z", "A"])

# ---------- 3. NPDA constructor and is_accepting ----------
# build the NPDA from the states, the list of final state names, the input symbols, and Z as the starting stack symbol
m = NPDA([q0, q1, q2], ["q2"], ["a", "b"], "Z")

# the first state in the list must be the start state
check("start state is q[0]", m.q[0].name, "q0")
# the final states list should be stored as given
check("final states", m.f, ["q2"])
# the input alphabet should be stored as given
check("sigma", m.sigma, ["a", "b"])
# a new NPDA's stack should start with just Z0
check("initial stack", m.stack, ["Z"])

# is_accepting means "final state OR empty stack", so these four cases cover every combination
# q2 is final, so True even though the stack isn't empty
check("final state, stack not empty", m.is_accepting(q2, ["Z"]), True)
# q0 isn't final and the stack isn't empty, so False
check("not final, stack not empty", m.is_accepting(q0, ["Z"]), False)
# q0 isn't final but the stack is empty, so True (the OR rule)
check("not final, stack empty", m.is_accepting(q0, []), True)
# both conditions hold, so True
check("final state, stack empty", m.is_accepting(q2, []), True)

# ---------- 4. a^n b^n through DeltaHat ----------
# each entry is (input string, should the machine accept it?)
tests = [
    # strings in a^n b^n (equal a's then b's, n >= 1) should be accepted
    ("ab", True),
    ("aabb", True),
    ("aaabbb", True),
    # these should be rejected: too many a's, too many b's, wrong order, uneven, and the empty string
    ("a", False),
    ("abb", False),
    ("ba", False),
    ("aab", False),
    ("", False),
]
# loop over every test string and its expected answer
for string, expected in tests:
    # run the string through DeltaHat and compare to the expected result
    check("DeltaHat '" + string + "'", m.DeltaHat(string), expected)

# ---------- 5. even-length palindromes (real nondeterminism) ----------
# p0 pushes the first half, p1 matches the second half, p2 is final
p0, p1, p2 = State("p0"), State("p1"), State("p2")
p0.setNext({
    # push every symbol read (the first character pushed ends up under the next one)
    ("0", "Z"): [(p0, "0Z")], ("1", "Z"): [(p0, "1Z")],
    ("0", "0"): [(p0, "00")], ("0", "1"): [(p0, "01")],
    ("1", "0"): [(p0, "10")], ("1", "1"): [(p0, "11")],
    # guess the middle of the string: switch to matching without reading input
    (EPSILON, "Z"): [(p1, "Z")],
    (EPSILON, "0"): [(p1, "0")],
    (EPSILON, "1"): [(p1, "1")],
})
p1.setNext({
    # each symbol must match the top of the stack, which is then popped
    ("0", "0"): [(p1, "")], ("1", "1"): [(p1, "")],
    # only Z left means everything matched, so go to the final state
    (EPSILON, "Z"): [(p2, "Z")],
})
pal = NPDA([p0, p1, p2], ["p2"], ["0", "1"], "Z")

palindrome_tests = [
    ("", True), ("00", True), ("0110", True), ("1001", True),
    ("01", False), ("011", False), ("0100", False),
]
for string, expected in palindrome_tests:
    check("palindrome '" + string + "'", pal.DeltaHat(string), expected)

# a symbol outside sigma should be rejected right away
check("symbol outside sigma", m.DeltaHat("abc"), False)

# ---------- summary ----------
# print a blank line to separate the summary from the test output
print()
# show how many tests passed and failed
print("passed:", passed, "failed:", failed)