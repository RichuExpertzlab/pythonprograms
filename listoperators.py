# # # list operators 

# # # + concantenation
# # # a=[10,20,30]
# # # b=[40,50]
# # # result=a+b
# # # print(result)

# # # result=[10,20,30,40,50]

# # # *

# # # a=[10,20,30]
# # # result=a*2
# # # print(result)


# # # fruits = ["Apple", "Mango"]

# # # print(fruits * 3)

# # # print([10, 20] * 1)
# # # print([10, 20] * 0)


# # # Membership operator -in
# # numbers = [10, 20, 30, 40, 50]

# # print(20 not in numbers)

# # numbers = [10, 20, 30, 40, 50]

# # print(100 not in numbers)

# # fruits = ["Apple", "Mango","Kiwi","Banana","Orange"]
# # search=input("Enter fruit name:")
# # if search in fruits:
# #     print("Fruit is avaliable")
# # else:
# #     print("Fruit is not available")    


# # # built-in function
# # # len()
# # # max()
# # # min()
# # # sum()
# # # sorted()
# # numbers = [10, 50, 20, 80, 30]

# # result = len(numbers)

# # print(result)
# # # max()
# # numbers = [10, 50, 20, 80, 30]

# # result = max(numbers)

# # print(result)
# # # min()
# # numbers = [10, 50, 20, 80, 30]

# # result = min(numbers)

# # print(result)

# # # sum()
# # numbers = [10, 50, 20, 80, 30]

# # # total = 0

# # # for num in numbers:
# # #     total = total + num
# # total=sum(numbers)

# # print(total)
# # # print("Total is",sum(numbers))

# # fruits = ["Apple", "Mango","Kiwi","Banana","Orange"]
# # print(sum(fruits))

# numbers=[
#     [10,20,30],
#     [40,50,60],
#     [70,80,90]
# ]

# print(sum(numbers[0]))

# print(sum(numbers[1]))

# print(sum(numbers[2]))
# total=0
# for row in numbers:
#     total=total+sum(row)
# print("Total sum:",total) 


# print(sum(numbers))

# numbers = [10, 50, 20, 80, 30]

# result = sorted(numbers)

# print(result)
# print(numbers)

numbers = [40, 10, 30, 20]

numbers.sort()

print(numbers)