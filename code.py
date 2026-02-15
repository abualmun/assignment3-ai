from constraint import Problem

problem1 = Problem()
problem1.addVariables(["A", "B", "C", "D", "E"], ["Red", "Green", "Blue"])
# define map 1 connections
edges1 = [("A","B"), ("A","C"), ("B","C"), ("B","D"), ("C","D"), ("C","E"), ("D","E")]
for edge in edges1:
    problem1.addConstraint(lambda x, y: x != y, edge)
print(f"Map 1: {problem1.getSolution()}")

problem2 = Problem()
problem2.addVariables(["A", "B", "C", "D"], ["Red", "Green", "Blue"])
edges2 = [("A","B"), ("A","C"), ("A","D"), ("B","C"), ("B","D"), ("C","D")]
for edge in edges2:
    problem2.addConstraint(lambda x, y: x != y, edge)
print(f"Map 2: {problem2.getSolution()}")

problem3 = Problem()
problem3.addVariables(["Center", "A", "B", "C", "D"], ["Red", "Green", "Blue"])
# check if 3 colors are sufficient for map 3
for node in ["A", "B", "C", "D"]:
    problem3.addConstraint(lambda x, y: x != y, ("Center", node))
ring_edges = [("A","B"), ("B","C"), ("C","D"), ("D","A")]
for edge in ring_edges:
    problem3.addConstraint(lambda x, y: x != y, edge)
print(f"Map 3: {problem3.getSolution()}")