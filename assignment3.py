# WARM-UP 1
# def shout(word):
#  print( word, "!!!")

# shout("Mine")
# shout("Hello")
# shout("Okay")

# WARM-UP 2
# def multiply(a,b):
#     return(a*b)
# result= multiply(3,4)
# print(result)

# WARM-UP 3

# def is_even(number):
#      if number % 2 == 0:
#       return True
#      else:
#       return False

# for number in range(1,11):
#   print(number, is_even(number))

# PROJECT

def check_guess(guess, secret):
    if guess == secret:
       print("You guessed the correct number")
    elif guess > secret:
       print("Too High!")
    else:
      print("Too Low!")  
  
check_guess(6,8)

def play():
  secret_number = 8
att_count = 0

for attempt in range(3):
   att_count = att_count + 1
   print("Attempt " + str(att_count ) + " of 3")
   guess = int(input("Guess a number between 1 and 10: "))

play()
check_guess(6,8)