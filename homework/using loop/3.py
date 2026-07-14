# Write function to check if a number is prime or not. Using this function, gdef is_prime(num):
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True
primes = []
num = 2
while len(primes) <= 20:
    if is_prime(num):
        primes.append(num)
    num=num+1
print(primes)