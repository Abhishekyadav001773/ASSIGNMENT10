# Write a python script to print first N even natural numbers in reverse order

n=int (input("Enter a number-:"))

even=2*n

while n>0:
    print (even)
    even=even-2
    n=n-1