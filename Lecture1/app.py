#calc the summation of 0 to 100
summation = 0
for i in range (0,101):
    summation = summation + i
    print(summation)
# starting point at 2 and end at 38. 
# 2 is inclsive
# 39 is exclusive. 
summation = 0
for i in range (2,39):
    summation = summation + (i**2) + 1
    print(summation)

# product has to be declared first at 1. Anything multiplied by 1 is anything.
product = 1
for i in range (3,15):
    product = product * i
    print(product)

# using the return function
def adder(num1,num2):
    ans = num1 +num2
    print(ans)
    return ans  
adder(10,42)

summation = adder(10,42)
print("This is the 2nd value", summation)

#/////////////////////////////////////
# Boolean 
def even(num):
    answer = num % 2
    return answer == 0

bro = even(4)
print(bro)

# write a for loop that prints all the numbers from 1 t0 100
# print "<n> is even" if is even
# print"<n> ia odd" if n is odd 
for i in range (1,101):
    if (even(i)):
        print(i, "is even")
    else:
        print(i, "is odd")

