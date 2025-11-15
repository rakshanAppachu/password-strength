import string
import getpass

def check_pwd():
    password = getpass.getpass("Enter Password: ")
    strength = 0
    remarks = ''
    lower_count = 0
    upper_count = 0
    num_count = 0
    wspace_count = 0
    special_count = 0

    for char in list(password):
        if char in string.ascii_lowercase:
            lower_count += 1
        elif char in string.ascii_uppercase:
            upper_count +=1
        elif char in string.digits:
            num_count += 1
        elif char == ' ':
            wspace_count +=1
        else:
            special_count +=1

    if lower_count >= 1:
        strength +=1
    if upper_count >= 1:
        strength +=1
    if num_count >= 1:
        strength +=1
    if wspace_count>=1:
        strength +=1
    if special_count>=1:
        strength +=1

    if strength == 1:
        remarks = "poor password, very weak"
    elif strength == 2:
        remarks = "poor password, try a better one"
    elif strength ==3:
        remarks = "weak password, try another"
    elif strength == 4:
        remarks = "weak password, can be better"
    elif strength == 5:
        remarks = "strong password"

    print('The password has: ')
    print(f"{lower_count} number of lowercase characters")
    print(f"{upper_count} number of uppercase characters")
    print(f"{num_count} number of numeric characters")
    print(f"{wspace_count} number of whitespace characters")
    print(f"{special_count} number of special characters")

    print(f" The Password Strength is:{strength}")
    print(f" Hint: {remarks}")

def ask_pwd(another_pwd=False):
    valid = False
    if another_pwd:
        choice=input('Do you want to enter another pwd (y/n): ')
    else:
        choice=input('Do you want to check pwd (y/n): ')

    while not valid:
        if choice.lower() == 'y':
            return True
        elif choice.lower() == 'n':
            return False
        else:
            print('Invalid, Try Again')

if __name__ == '__main__':
    print("welcome to password strength checker")
    ask_pw = ask_pwd()
    while check_pwd:
        check_pwd()
        ask_pw = ask_pwd(True)