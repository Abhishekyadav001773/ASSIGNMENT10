# 5. Write a python script to print first N odd natural numbers in reverse order

n=int (input ("Enter a number -:"))

odd= 2*n-1
while n>0:
    print(odd)
    odd -=2
    n-=1