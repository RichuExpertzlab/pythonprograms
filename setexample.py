
# numbers = {10, 20, 30, 40, 20, 10}

# print(numbers)
# print(type(numbers))

# num=set([10,20,30])

# numbers = [10, 20, 30, 20, 10]

# unique_numbers = set(numbers)

# print(unique_numbers)


# a=set()

# print(type(a))

fruits = {"Apple", "Mango", "Orange", "Banana"}

for fruit in fruits:
    print(fruit)


print("Apple" in fruits)

fruits.add("Kiwi")
print(fruits)

fruits.update(["Grapes","Pineapple"])
print(fruits)

fruits.remove("Kiwi")
fruits.discard("Orange")
x=fruits.pop()
print(x)
print(fruits)

fruits.clear()
print(fruits)
