students=["Anu","Rahul",23,5.6,True]
print(students)
print(students[0])
print(students[4])

students[0]="Ammu"
print(students)
# methods
fruits=["Apple","banana"]
fruits.append("Mango")
print(fruits)
fruits.insert(1,"Orange")
print(fruits)
more_fruits=["Kiwi","Grapes"]
fruits.extend(more_fruits)
print(fruits)

fruits.append(["kiwi","grapes"])
print(fruits)
fruits.remove("banana")
print(fruits)
# fruits.remove("banana")
fruits.pop(1)
print(fruits)
removed=fruits.pop()
print(removed)
fruits.clear()
print(fruits)

