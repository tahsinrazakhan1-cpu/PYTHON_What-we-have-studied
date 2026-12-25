# que 1 time converter
s = int(input())

h = s // 3600
m = (s % 3600) // 60
sec = s % 60

print(h, "h", m, "m", sec, "s")

# que 2 
name = input()

print(name.upper())
print(len(name.replace(" ", "")))

words = name.split()
initials = ""

for word in words:
    initials += word[0].upper()

print(initials)

# que s13 

p1 = input()
p2 = input()

if (p1 == p2):
    print("Draw")
elif p1 == "Scissors"  and p2 == "rock": 
    print("player 2 wins")
elif p1 == "rock"  and p2 == "Scissors": 
    print("player 1 wins")
elif p1 == "paper"  and p2 == "rock": 
    print("player 1 wins")
elif p1 == "rock"  and p2 == "paper": 
    print("player 2 wins")
elif p1 == "Scissors"  and p2 == "paper": 
    print("player 1 wins")
elif p1 == "paper"  and p2 == "Scissors": 
    print("player 2 wins")


# que 13 

n = int(input())

while n > 0 :
    print(n)
    n -= 1 
    
# que 14 

n = int(input())
sumi = 0 

for i in range(1, n+1):
    if i % 3 == 0 :
        sumi+=i
print(sumi)

# que 15

n = str(input())

if n == n[::-1]:
    print("Palindrome.")
else :
    print("Not Palindrome.")

# que 16 

n = int(input())

sumi = 0

for i in range(0,n):
    if n%i==0 :
        sumi += i 
        
        
if sumi == n :
    print("perfect")
else :
    print("Not Perfect")
    
# Problem 17. Digital Root Chain 

n = int(input())

print(n , end="")

while n >=10 :
    sumi = 0 
    while n > 0 :
        digit = n % 10 
        sumi += digit
        n //= 10 
    n = sumi
    print(" ->", n , end="")

# Problem 18. Armstrong Number

n = int(input())
k = n 
sumi = 0 
while k > 0 :
    digit = k    % 10 
    sumi += digit*digit*digit
    k //= 10  
    
if sumi == n :
    print("Armstrong")
else :
    print("Not Armstrong")
    

# Problem 19. Primes in a Range

a , b = map(int, input().split())

primes = []

for i in range(a , b+1):
    if i < 2 :
        continue
    
    is_prime = True
    
    for n in range(2,i):
        if i % n == 0 :
            is_prime = False
            break
    
    if is_prime:
        primes.append(i)


if primes :
    print(*primes)
else :
    print("None")
    
# problem 26 Class Result

n = int(input())

li = list(map(int,input().split()))
mM75 = []
count = 0
total = 0


for i in li :
    if i >= 75 :
        mM75.append(i)
    elif i < 40:
       count += 1
    
    total += i 

avg = total/n
if mM75:
    print(*mM75)
else :
    print("None")
print(count)
print(total)
print(f"{avg:.2f}")

# Problem 27. Running Total 

# i should dont waste a lot of the time i can do lot of more 

n = int(input())

li = list(map(int,input().split()))

total = li[0]
print(total,end = " ")
for i in range(1,len(li)):
    total += li[i]
    print(total,end = " ")
    
# Problem 28. Remove Duplicates

n = int(input())
li = list(set(map(int,input().split())))

print(*li)