num1 = float(input("enter a first number:"))
num2 = float(input("enter a second number:"))
print("Addition",num1+num2)
print("multiplication",num1*num2)

if num2 !=0:
   print("Division =",num1/num2)
   print("Floor Division=",num1//num2)
   print("Modulus =",num1%num2)
else:
    print("Divison,floor division and modulus are undefined for zero divisor.")
      
print("Exponentiation=",num1**num2)