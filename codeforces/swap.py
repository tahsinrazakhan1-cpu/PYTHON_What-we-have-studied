# # a = [7, 1, 10, 5, 0, 11, 6]
# # a.sort()
# # print(a)
# # # swaped = []

# # # while a:  
# # #     minu = min(a)
# # #     swaped.append(minu)
# # #     a.remove(minu)  

# # # print(swaped)


# l = [9,0,4,-6,7,8,2]
# # # fiel = l[0]
# # # while a :
# # #     if a

# for i in range(len(l)):
#     smallest = l[i]
#     for j in range(i+1,len(l)):
#         if l[j] < l[smallest]:
#             smallest = j 
#     l[i], 



data = [
    ["mighant", 99 , 4.75],
    ["mrianal", 67 , 5.0],
    ["aman", 67 , 4.75],
    ["  mighant", 99 , 5.0],
    ["rahul", 88 , 4.4]
]

L = sorted(data)
print(L)