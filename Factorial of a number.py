#Write a recursive function to calculate the factorial of a number n.
def factorial(n):
    if n==0 or n==1:
        return 1
    
    else:
        return n*factorial(n-1)

n=int(input("Enter the number: "))
if n>=0:
    print(f"The factorial of {n} is : ",factorial(n))
else:
    print(f"The factorial of {n} is not defined")