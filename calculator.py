print("** Basic Calculator Program ** \n Enter 2 numbers and the operation you wish to perform on them.")
num1=int(input('First number:'))
num2=int(input('Second number:'))
op=int(input('Operations: \n1. Addition \n2. Subtraction \n3. Multiplication \n4. Division\nOption:'))

match op:
  case 1:
    res=num1+num2
    sign='+'
  case 2:
    res=num1-num2
    sign='-'
  case 3:
    res=num1*num2
    sign='X'
  case 4:
    res=num1/num2
    sign='/'
print(f"{num1} {sign} {num2} = {res}")