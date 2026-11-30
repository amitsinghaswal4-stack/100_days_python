# name = input("What is your name? ")

# def greet():
#     print(f"Hi.. {name} Vadakam !! ")
#     print("I Hope you are doing good!!")
#     print("How can I help you !")

# greet()

#Functions with more than 1 input
# def greet(name,location):
#     full = (name + location).lower()
#     print(f"this is {full}")
#     # print(f"Hi {name} how is weather in {location}")

# greet("AMit","delhi")    

def calculate_love_score(name1,name2):
    full_name = (name1 + name2).lower()    
    true_count = 0
    love_count = 0
    for letter in "true":
        true_count += full_name.count(letter)
    for letter in "love":
        love_count += full_name.count(letter)
    print(f"your score is {true_count}{love_count}")
calculate_love_score("Kanye West","Kim Kardashian")

