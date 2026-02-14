#write a a for loop that prints all numbers from 1-100 inclusivee 100
# print "fizz" if the number is divisivle by 3
# print "buzz" if the number is divisible by 5
# print "fizbuzz" if the number is divisible by 3 and 5

#write whatever functions you need to accomplish this 

for i in range (1, 101):
    print(i)


def Fizzbuzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "Fizzbuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return n

for n in range(1, 101):
    print(Fizzbuzz(n))
