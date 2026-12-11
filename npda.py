# Aleighia, Toney (Delta hat)
# NPDA class: stores sigma, q, f, and the stack (starting with Z0), and exposes DeltaHat(String), which calls the search in simulation.py.

from copy import deepcopy
from simulation import simulate

class NPDA:
    # constructor: states, final state names, input symbols, initial stack symbol\
    def __init__(self, q, f, sigma=["0", "1"], Z0="Z"):
        self.q = deepcopy(q)            # Q, and q[0] is q0 
        self.f = deepcopy(f)            # F
        self.sigma = deepcopy(sigma)    # Σ
        self.Z0 = Z0                    # Z0
        self.stack = [Z0]               # stack starts with only Z0

    # accepts if the state is final OR the stack is empty
    def is_accepting(self, state, stack):
        return state.name in self.f or stack == []

    # TODO (Toney): DeltaHat(self, string), returns True if at least one path accepts
    def DeltaHat(self, string, trace=None):
        return simulate(self, string, trace)  

    # thin wrapper around DeltaHat (optional for readability, accepts(inp) vs DeltaHat(inp))
    def accepts(self, string):
        return self.DeltaHat(string)    