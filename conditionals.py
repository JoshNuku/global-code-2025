
# yob = int(input("Enter your year of birth: "))
# now = 2025
# if (now - yob) < 18:
# 	print("You're still a child")
# elif (now - yob) < 25:
# 	print("whoa! Still learning")
# else:
# 	print("OLD!")

def evens (arr):
    sum_ = 0
    for num in arr:
        if num % 2 == 0:
            sum_ += num
    return sum 
    

def isLeap (year):
    if year % 100 == 0:
        if year % 400 == 0:
            return f'{year} is a leap year'
        else:
            return f'{year} is not a leap year'
        
    elif year % 4 == 0:
        return f'{year} is a leap year'
    else:
        return f'{year} is not a leap year'
        
print(isLeap(2024))