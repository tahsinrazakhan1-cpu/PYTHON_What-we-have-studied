# d = {"a": 1}
# try:
#     print(d["z"])
# except KeyError:
#     print("no such key")     


# a = "abc"

# try :
#     print(int(a))
# except:
#     print("default")
    
# validete age 

# meow

age = int(input())

try :
    if age > 150 :
        raise ValueError("too large")
    elif age < 0 :
        raise ValueError("too small")
    else :
        age = age 
except ValueError as e :
    print(e)