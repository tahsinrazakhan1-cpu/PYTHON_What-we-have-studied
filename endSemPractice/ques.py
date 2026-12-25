
# que 1 time converter 
n = int(input())
hours = n //3600
minitues =( n % 3600 ) // 60 
sec = n % 60 
print(f"hours {hours} , minitues {minitues}, seconds {sec}")

# que 2  name bages 
name = input()
capital = name.upper()
without = capital.replace(" ","")
print(len(len(without)))
first_list = capital.split()
print(first_list[0][1]+first_list[1][0])