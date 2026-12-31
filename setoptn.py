# A = {10, 20, 30, 40}
# B = {30, 40, 50, 60}
# print("Set A:", A)
# print("Set B:", B)
# # Union Operation

# # |
# # union()
# print(A.union(B))
# print(A|B)
# 10,20,30,40,50,60
# # Intersection Operation

# # &
# # intersection()

# A = {10, 20, 30, 40}
# B = {30, 40, 50, 60}

# print(A.intersection(B))
# print(A&B)

# # Difference Operation
# # -
# # difference()

# A = {10, 20, 30, 40}
# B = {30, 40, 50, 60}

# print(A.difference(B))
# print(A-B)
# print(B.difference(A))
# print(B-A)

# # Symmetric Difference

# # ^
# # symmetric_difference()

# A = {10, 20, 30, 40}
# B = {30, 40, 50, 60}

# result = A.symmetric_difference(B)

# print(result)
# print( A ^ B)

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
C = {40, 60, 70, 80}

print(A.union(B,C))
print(A|B|C)

# 10,20,30,40,50,60,70,80
print(A.intersection(B,C))
print(A&B&C)

# {40}

result = A.difference(B, C)
print(result)
# {10,20}
print(A-B-C)

# print(A.symmetric_difference(B,C))
print(A^B^C)

# 10 =1 odd
# 20 =1 odd
# 30=2 even
# 40=3 odd 
# 50=1 odd
# 60=2 even 
# 70=1 odd
# 80=1 odd 

python = {"Anu", "Ravi", "Ammu", "Rahul"}

java = {"Ravi", "Meera", "Rahul", "Arun"}

react = {"Anu", "Ravi", "Arun", "John"}

# 1.Students enrolled in any course
# 2.Students enrolled in all three courses
# 3.Students enrolled only in Python
# 4. Students enrolled in an odd number of courses


A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print("Set A:", A)
print("Set B:", B)

# subset

# setA python

# setB python,java,react

A.issubset(B)