import random
print('Введи диапазон в котором будешь угадывать')
a = int(input('от '))
b = int(input('до '))
secret = random.randint(a, b)
attems = 0 
print('Я загадал число от ', a,'до ', b, 'попробуй отгадать пупсик)')
while True:
    guess = int(input('Ваши ставки мисье: '))
    attems += 1 
    if guess < secret:
        print('А мой больше, бебебе')
    elif guess > secret:
        print('Бро, у тебя он не настолько большой)')
    else:
        print('Ооооо дааааа, прямо в яблочко черт возьми, это ', secret, 'мать его. ', 'Кста, ты лажал вот столько ', attems)
        break
