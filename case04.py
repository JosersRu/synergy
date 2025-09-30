import random

def guess_the_number():
    print("Угадай заданное число от 1 до 100. Есть 10 попыток чтобы его угадать.")

    secret_number = random.randint(1, 100)
    attempts = 10

    while attempts > 0:
        try:
            guess = int(input("Введите ваше предположение: "))

            if guess < 1 or guess > 100:
                print("Введите число в диапазоне от 1 до 100.")
                continue

            if guess == secret_number:
                print(f"Поздравляю! Загаданное число {secret_number}!")
                break
            elif guess < secret_number:
                print("Слишком маленькое число.")
            else:
                print("Слишком большое число.")

            attempts -= 1
            if attempts > 0:
                print(f"У вас осталось {attempts} попыток.")
            else:
                print(f"К сожалению, вы не угадали. Загаданное число было {secret_number}.")

        except ValueError:
            print("Ошибка: введите целое число.")

if __name__ == "__main__":
    guess_the_number()
