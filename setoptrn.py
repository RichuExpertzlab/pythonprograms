# # subset
# A={10,20}
# B={10,20,30,40,50}

# print(A.issubset(B))

# A = {10, 20, 60}

# B = {10, 20, 30, 40, 50}

# print(A.issubset(B))
# print(A<=B)
# # superset

# # A = {10, 20, 30, 40, 50}

# # B = {10, 20}

# # print(A.issuperset(B))

# # A = {10, 20, 30}

# # B = {10, 20, 40}

# # print(A.issuperset(B))

# # # print(A>=B)

# # # Disjoint sets

# # # A = {10, 20, 30}

# # # B = {40, 50, 60}

# # # print(A.isdisjoint(B))

# # # python_students = {"Anu", "Ravi", "Ammu"}

# # # java_students = {"Meera", "Arun", "John"}

# # # print(python_students.isdisjoint(java_students))

# # A = {10, 20, 30}

# # B = {30, 10, 20}

# # print(A == B)

# # A = {10, 20, 30}

# # B = {30, 10, 40}

# # print(A != B)

# # # strict subset <
# # A = {10, 20}

# # B = {10, 20, 30}

# # print(A < B)

# # A = {10, 20}

# # B = {10, 20}

# # print(A < B)

# # strict superset >

# A = {10, 20, 30}

# B = {10, 20}

# print(A > B)

A={10,20,30}
B=A.copy()
print("Original set",A)
print("Copied set",B)