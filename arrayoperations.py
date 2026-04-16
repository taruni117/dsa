#traversal operation
'''a=[2,3,4,5,5]
for i in a:
  print(i)'''

#insert operation in array using append method
'''a=[1,2,3]
print(a)
a.append(5)
print(a)'''

#insert method
'''arr=[2,3,4,5]
print("before:",arr)
arr.insert(2,66)
print("after:",arr)
'''
#using both append and insert
'''n=int(input("enter size"))
a=[]
for i in range(n):
  a.append(int(input("enter the element()")))
print("array before insertion:",a)
index=int(input("enter index value to start"))
value=int(input("enter value to insert"))
a.insert(index,value)
print("array after insertion:",a)'''

#short code
'''a=list(map(int,input("enter your num:").split()))
print("before using insert method:",a)
index=int(input())
value=int(input())
a.insert(index, value)
print(a)'''

#using char
'''a=['a','b','c','d','f']
print("before insertion:",a)
index=2
value='c'
a.insert(index,value)
print("after insertion:",a)'''

#insert operation in array using char array with user input
'''n=int(input("size of an array:"))
a=[]
for i in range(n):
  a.append(input("enter your element:"))
print("array before insertion:",a)
index=int(input("enter index value to insert"))
value=input("enter the value")
a.insert(index,value)
print("after insertion:",a)'''

#delete operator
'''a=[1,2,3,4]
print("array before deletion",a)
a.pop(2)
print("array after deletion:",a)'''

#delete operator
'''a=[1,2,3,4]
print("array before deletion",a)
del a[2]
print("array after deletion:",a)'''

#remove
'''a=[1,2,3,4]
print("array before deletion",a)
a.remove(2)
print("array after deletion:",a)'''

#delete operation in array using user input
'''n=int(input("enter the number of elements:"))
a=[]
for i in range(n):
  a.append(int(input("enter elements:")))
print("array before deletion:",a)
value = int(input("enter the index value to delete:"))
a.remove(value)
print("array after deletion:",a)'''

#update operation of array
'''a=[2,3,4,5,6,7]
print("array before updation:",a)
a[3]=1
print("array after updation:",a)'''

#update operation using user input
'''n=int(input("enter array size:"))
a=[]
for i in range(n):
  a.append(int(input("enter an element:")))
print("array before updation",a)
index=int(input("enter index value to update:"))
value=int(input("enter a value to update:"))
a[index]=value
print("array after updation:",a)'''

#sorting operation in array
#ascending order
'''a=[5,3,4,6,2]
print("before sorting:",a)
a.sort()
print("after sorting:",a)'''

#descending order
'''a=[5,8,4,6,78]
print("before sorting:",a)
a.sort(reverse=True)
print("after sorting:",a)'''