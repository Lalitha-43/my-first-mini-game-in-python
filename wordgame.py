import random
words = ["vanilla","chocolate","butterscotch","black currant"]
words_to_guess = random.choice(words)
attempts = 0
print("welcome to icecream mela")
print("I'm thinking of an icecream rightnow")
while True:
    try:
        guess = input("Take a guess:")
        attempts += 1
        if(words_to_guess==guess):
            print(f"congratulations!, you gueesed it correctly in {attempts}attempts")
        elif(words_to_guess!= guess):

            print(" Oops! that's not my fav icecream try again!")

        else:
            print("your attempts are over you lose")    
            break
    except ValueError:
        print("please enter a valid icecream name")        