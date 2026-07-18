user = {}


def add_user():
    name = input('Enter name: ')
    password = input('Enter password: ')
    user[name] = password
    print(f'user {name} added!')


def login():
    name = input('Enter name: ')
    password = input('Enter password: ')
    if name in user and user[name] == password:
        print('Login successful!')
    else:
        print('Invalid credentials')


while True:
    print('1. Add user')
    print('2. Login')
    print('3. Quit')
    choice = input('choose: ')

    if choice == 1:
        add_user()
    elif choice == 2:
        login()
    elif choice == 3:
        break
