num = int(input("Enter the number to check if the number is armstrong or not: "))

sum = 0

temp = num
while temp>0:
    digit = temp % 10
    sum = sum + digit**3
    temp//= 10
    
if num == sum:
    print("Your number is armstrong")
else:
    print("Your number is not armstrong")