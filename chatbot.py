from datetime import datetime
import math

print("🤖 Hello! I am your Python Chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Bot: Goodbye! Have a great day!")
        break

    elif user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")

    elif "date" in user_input:
        print("Bot:", datetime.now().strftime("Today's date is %Y-%m-%d"))
    elif "time" in user_input:
        print("Bot:", datetime.now().strftime("The current time is %H:%M:%S"))

    elif "add" in user_input:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Bot: The sum is", a + b)

    elif "subtract" in user_input or "minus" in user_input:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Bot: The difference is", a - b)

    elif "multiply" in user_input:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Bot: The product is", a * b)

    elif "divide" in user_input:
        a = int(input("Enter numerator: "))
        b = int(input("Enter denominator: "))
        if b != 0:
            print("Bot: The result is", a / b)
        else:
            print("Bot: Cannot divide by zero!")

    elif "square root" in user_input:
        a = int(input("Enter a number: "))
        print("Bot: The square root is", math.sqrt(a))

    elif "square" in user_input:
        a = int(input("Enter a number: "))
        print("Bot: The square is", a**2)

    elif "power" in user_input:
        a = int(input("Enter base: "))
        b = int(input("Enter exponent: "))
        print("Bot: The result is", a**b)

    elif "percentage" in user_input:
        a = float(input("Enter total: "))
        b = float(input("Enter obtained: "))
        print("Bot: The percentage is", (b/a)*100, "%")

    # General Knowledge (Expanded)
    elif "capital of india" in user_input:
        print("Bot: New Delhi.")
    elif "largest ocean" in user_input:
        print("Bot: Pacific Ocean.")
    elif "fastest animal" in user_input:
        print("Bot: Cheetah.")
    elif "longest river" in user_input:
        print("Bot: Nile River.")
    elif "largest planet" in user_input:
        print("Bot: Jupiter.")
    elif "tallest mountain" in user_input:
        print("Bot: Mount Everest.")
    elif "deepest ocean trench" in user_input:
        print("Bot: Mariana Trench.")
    elif "first man on moon" in user_input:
        print("Bot: Neil Armstrong in 1969.")

    # Science Facts
    elif "speed of light" in user_input:
        print("Bot: 299,792,458 meters per second.")
    elif "gravity on earth" in user_input:
        print("Bot: 9.8 m/s².")

    # Coding Questions
    elif "factorial" in user_input:
        n = int(input("Enter a number: "))
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        print("Bot: Factorial is", fact)

    elif "armstrong" in user_input:
        n = int(input("Enter a number: "))
        s = sum(int(d) ** len(str(n)) for d in str(n))
        print("Bot: Armstrong Number" if s == n else "Bot: Not an Armstrong Number")

    elif "prime" in user_input:
        n = int(input("Enter a number: "))
        if n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1)):
            print("Bot: Prime Number")
        else:
            print("Bot: Not a Prime Number")

    elif "even" in user_input or "odd" in user_input:
        n = int(input("Enter a number: "))
        print("Bot: Even Number" if n % 2 == 0 else "Bot: Odd Number")

    elif "sum of digits" in user_input:
        n = int(input("Enter a number: "))
        total = sum(int(d) for d in str(n))
        print("Bot: Sum of digits is", total)

    elif "fibonacci" in user_input:
        n = int(input("Enter the number of terms: "))
        a, b = 0, 1
        for _ in range(n):
            print(a, end=" ")
            a, b = b, a + b
        print()

    elif "reverse number" in user_input:
        n = int(input("Enter a number: "))
        print("Bot: Reverse is", str(n)[::-1])

    elif "palindrome" in user_input:
        n = input("Enter a string or number: ")
        print("Bot: Palindrome" if str(n) == str(n)[::-1] else "Bot: Not a Palindrome")

    # Fun
    elif "joke" in user_input:
        print("Bot: Why did the computer show up at work late? It had a hard drive! 😆")

    elif "motivation" in user_input:
        print("Bot: Believe you can, and you’re halfway there. 💪")

    # Unknown response
    else:
        print("Bot: Sorry, I don't understand that yet.")
