'''import numpy as np

# ---------------------------
# Hopfield Auto-associative Memory
# ---------------------------

class Hopfield:
    def __init__(self, n):
        self.n = n
        self.W = np.zeros((n, n))

    def train(self, patterns):
        for p in patterns:
            p = np.array(p).reshape(-1, 1)
            self.W += p @ p.T
        np.fill_diagonal(self.W, 0)   # no self-connections

    def recall(self, pattern, steps=5):
        x = np.array(pattern).copy()
        for _ in range(steps):
            x = np.sign(self.W @ x)
            # Replace 0 with 1 (since sign(0)=0 in numpy)
            x[x == 0] = 1
        return x

# Utility to print nicely
def print_result(test, recalled):
    print(f"Test : {test}")
    print(f"Recall: {recalled.tolist()}\n")

# ---------------------------
# Part 1: Small patterns (length 4)
# ---------------------------
A1 = [-1, 1, -1, 1]
A2 = [1, 1, 1, -1]
A3 = [-1, -1, -1, 1]

net4 = Hopfield(4)
net4.train([A1, A2, A3])

print("=== Part 1: Length-4 patterns ===")
for test in [[-1, 1, -1, 1], [1, 1, 1, 1], [-1, -1, -1, -1]]:
    recalled = net4.recall(test)
    print_result(test, recalled)

# ---------------------------
# Part 2: Length-8 patterns
# ---------------------------
A1 = [1,1,1,1,1,1,1,1]
A2 = [1,1,1,1,-1,-1,-1,-1]
A3 = [1,1,-1,-1,1,1,-1,-1]
A4 = [1,-1,1,-1,1,-1,1,-1]

net8 = Hopfield(8)
net8.train([A1, A2, A3, A4])

print("=== Part 2: Length-8 patterns ===")
tests = [
    A1,                                    # exact
    [1,1,1,1,1,1,-1,1],                    # noisy (close to A1)
    [1,1,-1,-1,1,-1,-1,-1]                 # noisy (close to A3)
]
for test in tests:
    recalled = net8.recall(test)
    print_result(test, recalled)

# ---------------------------
# Part 3: Length-16 Walsh-style patterns
# ---------------------------
B1 = [1]*16
B2 = [1]*8 + [-1]*8
B3 = [1]*4 + [-1]*4 + [1]*4 + [-1]*4
B4 = [1,1,-1,-1]*4
B5 = [1,-1]*8

net16 = Hopfield(16)
net16.train([B1, B2, B3, B4, B5])

print("=== Part 3: Length-16 patterns ===")
tests = [
    B3,                                      # exact
    [1,1,1,1,-1,-1,-1,-1,1,1,-1,-1,1,1,-1,1] # noisy version of B4
]
for test in tests:
    recalled = net16.recall(test)
    print_result(test, recalled)
'''
a=[1,0,0,1,1,1,1,0,1,1]
class sol:
    def nextpat(self,x,i,c):
        if i+1<len(x)and x[i+1]==1:
            c[0]+=1
            self.nextpat(x,i+1,c)

    def findperm(self,x):
        c=[0]
        for i in range(len(x)):
            if x[i]==1:
                c[0]+=1
                self.nextpat(x,i,c)
        print(c)
obj=sol()
obj.findperm(a)