# # a=()

# # numbers=(10,20,30,40,50)

# # names=("Anu","Linu","Manu")

# # student=("Anu",23,86.9)

# # print(numbers)
# # print(names)
# # print(student)
# # print(type(names))

# # print(numbers[1:4])
# # print(numbers[:3])
# # print(numbers[2:])
# # print(numbers[::-1])

# # fruits = ("Apple", "Mango", "Orange")

# # for fruit in fruits:
# #     print(fruit)

# numbers = (10, 20, 10, 30, 10)

# print(numbers.count(10))
# fruits = ("Apple", "Mango", "Orange")

# print(fruits.index("Mango"))
# numbers = (10, 20, 30)

# numbers[0] = 100
# # operators
# print(numbers)
# a = (10, 20)
# b = (30, 40)

# print(a + b)
# print(a * 2)
# print(20 in a)
# print(50 not in a)

# numbers = (10, 20, 30, 40)

# print(len(numbers))
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))
# print(sorted(numbers))

# numbers=(10,)
# print(type(numbers))

# numbers=(10,20,30)

# temp=list(numbers)

# temp[0]=100

# numbers=tuple(temp)

# print(numbers)


# fruits = ("Apple", "Mango", "Orange")

# print("Mango" in fruits)
# print("Grapes" in fruits)

# print("Grapes" not in fruits)
# print("Apple" not in fruits)
# numbers = (10, 20, 10, 30, 10, 40)

# result = numbers.count(10)

# print(result)
# fruits = ("Apple", "Mango", "Apple", "Orange", "Apple")

# print(fruits.count("Apple"))
# print(fruits.count("Mango"))
# print(fruits.count("Grapes"))

# print(fruits.index("Apple"))
# print(fruits.index("kiwi"))

# numbers = (10, 20, 30, 40)

# print(len(numbers))
# numbers = (10, 50, 20, 80, 30)

# print(max(numbers))
# numbers = (10, 50, 20, 80, 30)

# print(min(numbers))

# numbers = (10, 20, 30, 40)

# print(sum(numbers))

# numbers = (50, 10, 40, 20, 30)

# result = sorted(numbers)

# print(result)
# print(type(result))


# tuple packing

# student=("Anu",25,"Python")
# print(student)

#unpacking

# student=("Anu",25,"Python")

# name,age,course=student

# print(name)
# print(age)
# print(course)

#unpacking using *

# numbers=(10,20,30,40,50,60)

# # a,*b,c=numbers
# # print(a)
# # print(b)
# # print(c)

# for num in numbers:
#     print(num)

# for i in range(len(numbers)):
#     print(numbers[i])   


# for index,num in enumerate(numbers):
#     print(index,num)

# students=(
#     ("Arun",85),("Anu",90),("Rahul",75)
# )
# print(students)
# print(students[0])
# print(students[1])
# print(students[2])

# print(students[0][0])
# print(students[1][0])
# - students[0] → ("Arun", 85)
# - students[0][0] → "Arun"

# students = (
#     ("Arun", 85),
#     ("Anu", 90),
#     ("Rahul", 75)
# )

# print(students[-1])
# print(students[-1][0])
# print(students[-1][1])
# print(students[-2][0])

# for student in students:
#     print(student[0])

#     1. Tuple Analysis
# Create a tuple of 10 numbers and:
# - Find the maximum and minimum values.
# - Calculate the sum of all elements.
# - Count how many times a particular number appears.
# - Print the tuple in reverse order.

# print("Reverse",numbers[::-1])

# 3. Nested Tuple Operations

# Create a nested tuple containing details of 4 employees (ID, name, salary).
# - Print the names of all employees.
# - Find the employee with the highest salary.
# - Calculate the average salary.
# - Display employees earning more than 30,000.

employees=(
  (101,"Arun",25000),
  (101,"Meera",35000),
  (103,"Rahul",40000),
  (104,"Anu",30000)
  )

print("Employee names:")

for emp in employees:
    print(emp[1])

salaries=[]
for emp in employees:
    salaries.append(emp[2])

highest_sal=max(salaries)    
print("\n Highest salary:",highest_sal)


total=sum(salaries)
avg=total/len(employees)

for emp in employees:
    if emp[2]>30000:
        print(emp)