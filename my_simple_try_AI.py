# It first asks the user for an integer input.

# Then it tells the user whether that integer is even or odd.

# Then it asks the user whether she wants to play this game again.

# If the user inputs y for yes, then the function repeats.

# If the user inputs anything other than y, then it prints out Goodbye. and quits.

# (this AI looks a lot like a user menu for a text application!)

def EvenOROdd():
    input_value=int(input("please enter an integer number 1,24,10..:  "))
    result=input_value%2
    if result==0:
        print("the number u entered is even 😜")
    else:
        print("the number u enterd is odd number 😇")
                   

def Ask_User():
     user_intrest=input("do you want to play the game again 😎? press Y for yes ").capitalize()
     if user_intrest=="Y":
          EvenOROdd()
     else:
          print("Goodbye👋")      
     
try:
    EvenOROdd()
except ValueError:
    print("OOps! invalid input!😏") 
    EvenOROdd()
else:
   Ask_User()

"""" OR"""

# def interact():
#     while True:
#         try:
#             user_input = int(input('Please input an integer:'))     # try to turn user input into an integer
#         except ValueError:
#             print('Please input integers only.')  # print a message if user didn't input an integer
#         else:
#             print('{} is {}.'.format(user_input, 'even' if user_input % 2 == 0 else 'odd'))     # print even/odd if the user input an integer
#         finally:    # regardless of the previous input being valid or not
#             user_input = input('Do you want to play again? (y/N):')     # ask if the user wants to play again
#             if user_input != 'y':       # quit if the user didn't input `y`
#                 print('Goodbye.')
#                 break   # break the while loop to quit