#searching an element and returing the index value
'''arr=list(map(int,input("enter elements with spaces").split()))
search=int(input("enter the element to be searched:"))
found=False
for i in range(len(arr)):
  if arr[i]==search:
    print("element found at index:",i)
    found=True
    break
if not found:
  print("elements not found !!!")'''


'''arr=input("enter elements with spaces").split()
search=input("enter the element to be searched:")
found=False
for i in range(len(arr)):
  if arr[i]==search:
    print("element found at index:",i)
    found=True
    break
if not found:
  print("elements not found !!!")'''

'''arr=input("enter elements with spaces")
search=input("enter the element to be searched:")
found=False
for i in range(len(arr)):
  if arr[i]==search:
    print("element found at index:",i)
    found=True
    break
if not found:
  print("elements not found !!!")'''

'''arr=list(map(int,input("enter elements ").split()))
num=3
found=False
for i in arr:
  if i >num:
    print(i)
    found=True
if not found:
  print("elements not found !!!")'''

#frequency of all occurances
'''arr=list(map(int,input("enter numbers:").split()))
freq={}
for num in arr:
  if num in freq:
    freq[num]+=1
  else:
    freq[num]=1
for key in freq:
  print(key, ":",freq[key],"times.")'''


arr=list(map(int,input("enter numbers:").split()))
n=int(input("enter total number count:"))
e_sum=n*(n+1)//2
o_sum=sum(arr)
print("missing number:",e_sum-o_sum)