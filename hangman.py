import random

words = [
    "apple", "chair", "house", "tiger", "pencil",
    "pizza", "water", "school", "phone", "flower"
]
hints = {
    "apple": "A fruit",
    "chair": "You sit on it",
    "house": "A place where you live",
    "tiger": "A wild animal",
    "pencil": "Used for writing",
    "pizza": "A popular food",
    "water": "You drink it",
    "school": "A place where students learn",
    "phone": "Used to call people",
    "flower": "A colorful part of a plant"
}
print("------------ GAME START ------------")
word = random.choice(words)
print("Hint =", hints[word])
hidden_word = ["_"] * len(word)

wrong_guesses=0
max_wrong_guesses=6
print(hidden_word)
while wrong_guesses < max_wrong_guesses and "_" in hidden_word:

    guess = input("Guess a letter: ").lower()
    
    if guess in word:
     print("Correct!")
     for i in range(len(word)):
            if word[i] == guess:
             hidden_word[i] = guess
        
     print(hidden_word)
    else:
     wrong_guesses += 1
     print("Wrong guess!")
     print("wrong guesses:", wrong_guesses,"/6")
    
    print(" ".join(hidden_word))

if "_" not in hidden_word:
    print("🎉 You won!")
    print("The word was:", word)

else:
    print("😔 Game over!")
    print("The word was:", word)
