# 1606A
t = int(input())
for _ in range(len(t)):
    strungu = input()
    i = 0
    countAB = 0
    countBA = 0
    while i < len(strungu):
        if strungu[i] == a :
            if strungu[i+1] == b :
                countAB+=1
        if strungu[i] == b :
            if strungu[i+1] == a :
                countBA +=1
        