# n = int(input())
# i = 0
# while i <= n :
#     if i % 2 != 0 :
#         print(i , end = " ")
#     i+=1
    
# n = int(input())
# i = 0
# while i <= n :
#     if i % 2 == 0 :
#         print(i , end = " ")
#     i+=1
    

# r,c = map(int,input().split())
# i = 0
# l = 1 
# while i < r :
#     j = 0
#     while j < c :
#         print(l,end=" ")
#         j+= 1 
#         l+=1 
#     print()
#     i+=1
\

n = int(input())
N = list(map(int,input().split()))

i = 0
expensive_med = [] 
count_l50 = 0
while i<n:
    if N[i] > 100 :
        expensive_med.append(N[i])
    if N[i] < 50 :
        count_l50 += 1 
    
    i+= 1
grand_total = sum(N)

print(*expensive_med)
print(count_l50)
print(grand_total)
print(f"{grand_total*0.90:.2f}")
