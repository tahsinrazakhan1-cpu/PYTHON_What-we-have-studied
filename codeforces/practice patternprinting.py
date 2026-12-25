# # your code goes here
# n = int(input())
# T = True
# i = 0
# while i < n :
#     K = True 
#     if not T :
#         K = False  
#     j = 0
#     while j <= i :
#         if K :
#             print(1, end = " ")
#         else :
#             print(0 , end = " ")
#         K = not K
#         j+=1
#     T = not T 
#     print()
#     i += 1

# your code goes here
n = int(input())
T = True
i = 0
while i < n :
    K = True 
    if not T :
        K = False  
    j = 0
    while j <= i :
        if K :
            print(1, end = " ")
        else :
            print(0 , end = " ")
        K = not K
        j+=1
    T = not T 
    print()
    i += 1