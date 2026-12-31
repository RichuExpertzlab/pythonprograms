# students=[
#     ["Anu",23,"python"],
#     ["Ammu",21,"java"],
#      ["Linu",21,"Python"]
# ]
# print(students[0])
# print(students[0][2])
# print(students[1][2])

# students[1][2]="React"
# print(students[0])

# for s in students:
#     print("Name: ",s[0])
#     print("Age: ",s[1])
#     print("Course: ",s[2])
#     print()
# enumerate
students=["Anu","Ammu","Linu"]
for student in students:
        print(student)

for index,student in enumerate(students,start=1):
    print(index,student)

# print(students[-1])
# print(students[-2])
# print(students[-3])
# -5 -4 -3 -2 -1
fruits=["apple","banana","orange","grapes","kiwi"]
print(fruits[1:4])
print(fruits[:3])
# Get elements from index 2 to the end
print(fruits[2:])
print(fruits[::3])
print(fruits[::-1])
print(fruits[-3:-1])

# list[0:3] =first three elements
# list[1:4]=elements from index 1 to 3
# list[:3]=from beginning to index 2
# list[2:]=from index 2 to the end
# list[:]=entire list
# list[::2]=every second element
# list[::3]=every third element
# list[::-1]=reverse the list
# list[-3:-1]=elements from negative index -3 to -2

# numbers = [10, 20, 30, 40, 50, 60, 70, 80]
# print(numbers[2:6])
# print(numbers[1:7:2])
# print(numbers[1::2])
# print(numbers[-5:-1])
# print(numbers[::-2])
# print(numbers[6:1:-2])

# for n in numbers:
#     print(n)
# for n in range(len(numbers)):
#     print(n) 
# Find the largest number
# numbers = [25, 10, 45, 80, 35, 60]
# largest=numbers[0]
# # largest=80
# for num in numbers:
#          if num>largest:
#             largest=num
# print(largest)            

# fruits = ["Apple", "Mango", "Orange"]
# fruits[1] = "Banana"

# print(fruits)

# fruits[-1] = "Grapes"

# numbers = [10, 20, 30, 40, 50]

# numbers[1:3] = [100, 200]

# print(numbers)
students = ["Anu", "Ravi", "Meera"]

print("Before updating:", students)

index = int(input("Enter index to update: "))
name = input("Enter new student name: ")

students[index] = name

print("After updating:", students)

local scope
global scope


x = 100

def show():
    y = 50
    print(x)
    print(y)

show()
print(y)
print(x)
