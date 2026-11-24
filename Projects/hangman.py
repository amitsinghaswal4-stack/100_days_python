import random

d_list = ["user","car","fruit","water","stage","winter"]
random_word = random.choice(d_list)

word_length = len(random_word)

display = []
for _ in range(word_length):
    display.append("_")

print(random_word)
print(" ".join(display))    

#Now ask for user response

guess = input("Guess the word: ").lower
for x in random_word:
    if x == guess:
        print("right")
    else:
        print("wrong")    


