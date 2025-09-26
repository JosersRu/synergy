import math

def calculate_factorial(n: int) -> int:
    return math.factorial(n)

def main():
    try:
        user_input = input("Введите положительное целое число: ")
        number = int(user_input)
        if number < 0:
            print("Error: число должно быть неотрицательным.")
            return
        result = calculate_factorial(number)
        print(f"Факториал числа {number} равен {result}")
    except ValueError:
        print("Ошибка: введите корректное целое число.")

if __name__ == "__main__":
    main()
