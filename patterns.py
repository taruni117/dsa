#square pattern 
'''n=int(input("Enter the number of rows: "))
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()'''
#hollow square pattern
'''n=int(input("Enter the number of rows: "))
for i in range(n):
  for j in range(n):
    if i==0 or j==0 or i==n-1 or j==n-1:
      print("*", end=" ")
    else:     
      print(" ", end=" ")
  print()'''

#hollow digonal pattern
'''n=int(input("Enter the number of rows: ")) 
for i in range(n):
  for j in range(n):
    if i==0 or j==0 or i==n-1 or j==n-1 or i==j or i+j==n-1:
      print("*", end=" ")
    else:     
      print(" ", end=" ")
  print() '''

#anti hollow digonal pattern
'''n=int(input("Enter the number of rows: ")) 
for i in range(n):
  for j in range(n):
    if i==0 or j==0 or i==n-1 or j==n-1 or i==j or i+j==n-1:
      print(" ", end=" ")
    else:     
      print("*", end=" ")
  print()'''

#hour glass pattern
'''n=int(input("Enter the number of rows: "))
for i in range(n):
  for j in range(n):
    if i==0 or i==n-1 or i==j or i+j==n-1:
      print("*", end=" ")
    else:     
      print(" ", end=" ")
  print()'''

#plus or cordinal pattern
'''n=int(input("Enter the number of rows: ")) 
for i in range(n):
  for j in range(n):
    if i==n//2 or j==n//2:
      print("*", end=" ")
    else:     
      print(" ", end=" ")
  print()'''

#astrick pattern
'''n=int(input("Enter the number of rows: "))
for i in range(n):
  for j in range(n):
    if i==n/2 or j==n//2 or i==j or i+j==n-1:
      print("*", end=" ")
    else:     
      print(" ", end=" ")
  print()'''

#right angle triangle pattern
'''n=int(input("Enter the number of rows: "))
for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    print()'''

#hollow right angle triangle pattern
'''n=int(input("Enter the number of rows: "))
for i in range(n):
    for j in range(i+1):
        if j==0 or i==n-1 or i==j:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''

#mirrored right angle triangle pattern
'''n=int(input("Enter the number of rows: "))
for i in range(n):
    for j in range(n):
        if j>=n-i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''

#mirrored hollow right angle triangle pattern
'''n=int(input("Enter the number of rows: "))
for i in range(n):
    for j in range(n):
        if j==n-i-1 or i==n-1 or j==n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''

#pyramid pattern
n=int(input("Enter the number of rows: "))
for i in range(n):
    for j in range(n-i-1):
        print(" ", end=" ")
    for k in range(2*i+1):
        print("*", end=" ")
    print()

    