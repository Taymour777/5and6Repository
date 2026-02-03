name = input("What is your name? ")
print("Nice to meet you", name)
age = input("What is your age? ")
try:
    age = int(age)
    print("You were born in", 2025-age)
except ValueError:
    print("That is not a proper age/number")
    print("Don't be smart with me.")
except NameError:
    print("You are misspelling something")
except:
    print("This will catch all other exceptions")
else:
    print("Thanks for playing fair")
finally:
    print("This will be done no matter what")