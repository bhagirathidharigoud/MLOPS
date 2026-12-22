# num=int(input("Enter a number:"))
# while num>1:
#     if num%2==0:
#         num=num/2
#     else:
#         num=3*num+1
#     print(num)


# n=int(input("Enter a number:"))
# temp=n
# sum=0
# while n>0:
#     digit=n%10
#     fact=1
#     for i in range(1,digit+1):
#         fact=fact*i
#     sum=sum+fact
#     n=n//10
# if sum==temp:
#     print("The number is a strong number")
# else:
#     print("The number is not a strong number")

# def addition(a,b):
#     return a+b
# result=addition(10,20)
# print(result)

# b=[1,2,3,4,5]
# print(b)
# print(b[3])
# print(b[1:4])
# print(b[-3])
# print(b[-3:-1])

# list slicing
# a=[1,2,3,4,5]
# print(a[1:4])

# append()
# a.append(6)
# print(a)

#insert()
# a.insert(2,7)
# print(a)

#remove()
# a.remove(3)
# print(a)

#dictionary
# collection of key-value pairs
# odered
# changeable
# no duplicate keys

student={
    "name":"bhagirathi","age":22,"branch":"cse"
    }
print(student)
print(student["name"])