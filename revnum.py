#write a code to reverse a given number
'''n=int(input("enter a number:"))
while n!=0:
  r=n%10
  print(r, end="")
  n=n//10'''

n=int(input("enter a number:"))
s=0
while n!=0:
    r=n%10
    s=(s*10)+r
    n//=10
print("reverse:",s)