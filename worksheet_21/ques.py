# # # # # # def insertion_sort(a):
# # # # # #     for i in range(1,len(a)):
# # # # # #         key = a[i]
# # # # # #         j = a[i-1]
# # # # # #         if 
# # # # # def insertion_sort(a):
# # # # #     for i in range(1, len(a)):
# # # # #         j = i

# # # # #         while j > 0 and a[j] < a[j - 1]:
# # # # #             a[j], a[j - 1] = a[j - 1], a[j]
# # # # #             j -= 1


# # # # # n = int(input())
# # # # # a = list(map(int, input().split()))

# # # # # insertion_sort(a)

# # # # # print(*a)


# # # # mixed = [3, "apple", 1]
# # # # mixed.sort()
# # # # print(mixed)

# # # a = [1, 2, 3]
# # # b = a                
# # # b.append(4)
# # # print(a)             
# # # print(a is b)        
# # # # NOT a copy — a second name for the SAME object
# # # # (a) ____________
# # # #

# # x = 5
# # y = x                
# # y = y + 1            
# # print(x, y)          
# # s1 = "hello"
# # s2 = s1
# # s2 = s2.upper()      
# # print(s1, s2)        
# # # alias: both name the object 5
# # # builds a NEW object 6, rebinds y to it
# # # (a) ____________
# # # upper() RETURNS a new string (⟳ Class 18: immutable!)
# # # # (b) ___________

# # def probe(param):
# #     print("inside :", id(param))
# #     print("same object?", param is big)

# # big = list(range(1_000_000))
# # print("outside:", id(big))
# # probe(big)

# # def drain_sum(a):
# #     total = 0
# #     while a:                 
# #         total += a.pop()     
# #     return total
# # nums = [5, 2, 9, 1]
# # print(drain_sum(nums))       
# # print(nums)                  
# # # while the list still has items...
# # # ...eat one and add it
# # # (a) ____________
# # # (b) ____________\
# def sorted_copy(a):
#     a = a[:]                 
#     # <-- the shield: one line
#     for i in range(1, len(a)):
#         key = a[i]
#         j = i - 1
#         while j >= 0 and a[j] > key:
#             a[j + 1] = a[j]
#             j -= 1
#         a[j + 1] = key
#     return a


# nums = [5, 2, 9, 1]
# print(sorted_copy(nums))     
# # (a) ____________
# print(nums)  

def play_round_bad(score, rank, points):
    score = score + points       
    # a new int is built; local name rebinds
    if score >= 500:
        rank = "GOLD"            
score = 420
rank = "SILVER"
play_round_bad(score, rank, 100)
print(score, rank)               
# a new string; local name rebinds
# (a) ____________