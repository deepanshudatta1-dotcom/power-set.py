input("A set with n elements has 2^n subsets. press enter")
print("3 elements 2^3=",2**3,"subsets")
print("mask 5 = binary", bin(5)[2:],"selects postion 0 and 2")
input("press enter to continue")

n=int(input("enter number of elements(try 4 or 5): "))
guess=input("how many subsets does a set of "+str(n)+" elements have? ")
input("each element is in or out -2 choices per element. press enter")
print("",n,"elements subsets:",2**n,"your guess:",guess)