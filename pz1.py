print('Hello!')
a=str(input('Vvedi imya\n'))
print('Hello, ', a, '!')
a1 = int(input('pervoe chislo\n'))
a2 = int(input('vtoroe chislo\n'))
print(a1+a2)
a3 = int(input('pervoe chislo1\n'))
a4 = int(input('vtoroe chislo1\n'))
print(a3+a4, a3-a4, a3*a4, a3/a4, a3//a4, a3%a4, a3**a4)
a5 = int(input('eshe odno\n'))
if a5%2==0:
    print('chetn')
else:
    print('nechetn')

a6 = int(input('eshe odno\n'))
if a6==0:
    print('nol')
elif a6<0:
    print('minus')
else:
    print('plus')

a7 = int(input('tabl umn eshe\n'))
print(a7*1,'\n',a7*2,'\n',a7*3,'\n',a7*4,'\n',a7*5,'\n',a7*6,'\n',a7*7,'\n',a7*8,'\n',a7*9,'\n',a7*10)

import math
number = int(input('fact eshe'))
result = math.factorial(number)
print(f"Факториал {number} равен {result}")

number1 = int(input('prost eshe\n'))
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True
print(f"{number1} простое? {is_prime(number1)}")

a10 = int(input('odno is trex\n'))
a20 = int(input('odno is trex\n'))
a30 = int(input('odno is trex\n'))
print(max(a10,a20,a30))
print(min(a10,a20,a30))


