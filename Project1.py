import random

print("Ты зашел в игру ' Угадай число!'")
print("Твоя задача отгадать число от 1 до 100")
r =  random.randint(1,100)
attemps = 5

while attemps > 0:
    attemps = attemps-1
    user = int(input("Введите число: "))
    if user == r:
        print("Умничка, ты отгадал!")
    else:
        print("Ты не умничка, не верно!")
        if  r > user :
            print("Загаданное число больше")
            break
        else:
            print("Загаданное число меньше")
print("Загаданое число", r)