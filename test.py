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

# ---------- States ----------
    # q0 = State("q0")

# q0: set next
    # q0.setNext({("0", "Z"): [(q0, "XZ")]})

# Create the NPDA 
    # npda = NPDA([q0, q1, qf], ["qf"], ["0", "1"], "Z")

print()
for string in [""]:
    run_string(npda, string)

