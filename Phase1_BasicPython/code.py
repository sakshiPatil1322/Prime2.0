# Str = input("Enter a word: ")
# count = 0
# for ch in Str:
#     if(ch=="a" or ch=="e" or ch=="i" or ch=="o" or ch=="u"):
#         count+=1
# print(count)

# for i in range(5):
#     print(i)

# print("\n")

# for i in range(1,5):
#     print(i)

# print("\n")

# for i in range(1,10,2):
#     print(i) 

# Lambda Functions

# sum = lambda a,b,c: a+b+c
# print(sum(1,2,3))

# salary = int(input())
# if(salary<30000):
#     print("tax =", salary*(5/100))
# elif(salary>=30000 and salary<=70000):
#     print("tax = ",salary*(15/100))
# elif(salsry>70000):
#     print("tax= ",salary*(25/100))
# # print(type(salary))

# flag = False
# Targate = 20
# while(flag== False):
#     no = int(input("Enter a Number:"))
#     if(no < Targate):
#         print("Too low lets guess another number")
#     elif(no>Targate):
#         print("Too high lets guess another number ")
#     else:
#         print("You win!!!")
#         flag==True

# String Formating

# a=10
# b=20
# sum=a+b
# print("sum of {} and {} is {}".format(a,b,sum))
# print("sum of {0} and {1} is {2}".format(a,b,sum))
# print("sum of {1} and {0} is {2}".format(a,b,sum))

# f-String Formating
# print(f"sum of {a} and {b} is {a+b}")

# List
# Lists are mutable

list1 = ["abc",1,21.23,"a",2,4,5]

# print(list1)
# print(list1[2])
# list1[2]=70
# print(list1)
# print(list1[1:3])
# list1.append("x")
# list1.insert(1,31)
# print(list1)
# # list1.sort()
# # print(list1)
# list1.reverse()
# print(list1)


# Tuples
# Tuples are Immutable
 
# tup=(1,2,21.2,"abc","v",34)

# print(tup.index(2))
# print(tup.count(2))
# print(tup)


# Dictionary

info = {
    "name":"Sakshi",
    "CGPA": 9,
    "Subject":["math","eng","phy","chem"]
}

print(info)