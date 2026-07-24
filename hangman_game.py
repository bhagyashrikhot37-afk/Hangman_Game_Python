import random

# ==============================
# PROFESSIONAL HANGMAN GAME
# ==============================

words = {
    "Python": ["python", "variable", "function", "program"],
    "Animals": ["tiger", "elephant", "zebra", "lion"],
    "Fruits": ["apple", "banana", "mango", "orange"]
}

print("=" * 45)
print("        HANGMAN GAME")
print("=" * 45)

name = input("Enter Your Name: ")
print(f"\nWelcome, {name}!")

print("\nChoose Category")
print("1. Python")
print("2. Animals")
print("3. Fruits")

choice = input("\nEnter Choice (1-3): ")

if choice == "1":
    category = "Python"
elif choice == "2":
    category = "Animals"
elif choice == "3":
    category = "Fruits"
else:
    print("Invalid Choice")
    exit()

word = random.choice(words[category])

guessed = []
lives = 6

while lives > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nCategory :", category)
    print("Word     :", display)
    print("Lives    :", "❤️" * lives)

    if "_" not in display:
        print("\n🎉 Congratulations!", name)
        print("You guessed the word:", word.upper())
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet.")
        continue

    if guess in guessed:
        print("Already guessed.")
        continue

    guessed.append(guess)

    if guess in word:
        print("✅ Correct")
    else:
        lives -= 1
        print("❌ Wrong Guess")

if lives == 0:
    print("\n💀 Game Over")
    print("Correct Word:", word.upper())

print("\nThank You For Playing!")