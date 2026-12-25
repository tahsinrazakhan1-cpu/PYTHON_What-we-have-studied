# # def greet():
# #     print("hello")


# # print(type(greet))
# # g = greet
# # g()
# # print(g is greet)
# # say_hi()

# # def say_hi():
# #     print("hi")

# # def final_price(price):
# #     return price + price * 12 / 100 + 10

# # toolbox = [final_price, len, max]
# # print(toolbox[0](500))     
# # print(toolbox[1]("hi"))    
# # # (a) ____________
# # # (b) ___________

# def cheer():
#     print("hello")
# x = cheer()
# print(x)

# print([1,2]*3)

def double(x):
    x = x * 2              
    print("inside :", x)
    return x 

n = 7
y =double(n)
print("outside:", n)
print("outside:", y)