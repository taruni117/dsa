#nivins number
n=int(input("enter a number:"))
copy=n
s=0
while n!=0:
    r=n%10
    s+=r
    n//=10
if copy%s==0:
    print(copy,"is a nivins number")  

else:
    print(copy, "not nivins number")
