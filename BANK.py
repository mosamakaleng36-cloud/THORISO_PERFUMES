# ERROR TEXT becomes red
# MESSAGE TEXT becomes green
# INPUT TEXT becomes blue
import random
# COLORS TO USE, TO RETURN A TEXT OF A DESIRED COLOR
Yellow = "\033[93m"
Red = "\033[91m"
Blue = "\033[94m"
Green = "\033[92m"
Purple = "\033[95m"
Cyan = "\033[96m"
Reset = "\033[0m"

# Enter a pin of five random numbers only
print(f'{Green}#####WELCOME TO ATM BANK#####{Reset}')
pin = input(f'{Cyan}Enter Pin: {Reset}')

if pin.isdigit() and len(pin) == 5:
    print(" ")

    # Enter your name and surname alpabet only
    name = input(f'{Cyan}Name: {Reset}')
    surname = input(f'{Cyan}Surname: {Reset}')

    # IF YOUR NAME AND SURNAME AND A PIN IS CORRECT WE CONTINUE TO THE NEXT STEP
    if not name.isalpha() or not surname.isalpha():
        message1 = f'{Red}Error, ENTER YOUR NAME/SURNAME{Reset}'
        print(message1)
        print(f'{Red}NAME AND SURNAME SHOULD CONTAIN ALPHABET ONLY{Reset}')
    else:
        message1 = f'{Green}CONTINUE{Reset}'
        print(" ")

        if message1 == f'{Green}CONTINUE{Reset}':
            message2 = f'{Green}TRANSECTION{Reset}'
            print(message2)
            print(f"1: {Yellow}Send Cash{Reset} \n2: {Yellow}Pay beneficiary{Reset} \n3: {Yellow}Buy Airtime, Data, Voice{Reset} \n4: {Yellow}Buy Voucher{Reset} \n5: {Yellow}Buy electricity{Reset}")
            print(" ")
            # ON THIS STEP WE ARE GIVEN AN OPTION TO CHOOSE WHAT TYPE OF A PRODUCT WE NEED THE OPTIONS ARE ABOVE AND PUT THE VALUE BELOW
            if message2 == f'{Green}TRANSECTION{Reset}':
                Option = input(f'{Cyan}option: {Reset}')
                OPTION = int(Option)
                if OPTION == 1:
                    message3 = f'{Cyan}Send Cash{Reset}'
                elif OPTION == 2:
                    message3 = f'{Cyan}Pay beneficiary{Reset}'
                elif OPTION == 3:
                    message3 = f'{Cyan}Buy Airtime, Data, Voice{Reset}'
                elif OPTION == 4:
                    message3 = f'{Cyan}Buy Voucher{Reset}'
                elif OPTION == 5:
                    message3 = f'{Cyan}Buy electricity{Reset}'
                else:
                    message3 = f'{Red}ERROR INCORRECT INPUT{Reset}'

        # ON THIS CODE WE CONTINUE TO SEND CASH TO SOMEONE USING A CARDLESS WITHDRAWAL
        # AND YOU HAVE TO PROVIDE A PIN AND THE AMOUNT TO BE SENT AND A VOUCHER WILL BE PROVIDED AUTOMATICALLY TO USE TO GET THE MONEY
            if message3 == f'{Cyan}Send Cash{Reset}':
                Amount1 = input(f'{Cyan}Amount: {Reset}R')
                if Amount1.isdigit() and int(Amount1) >= 10 and int(Amount1) <= 10000:
                    create_pin = input(f'{Cyan}Pin: {Reset}')
                    if create_pin.isdigit and len(create_pin) == 4:
                        print(" ")
                        Reference_number = [random.randint(
                            1000000000, 9999999999) for _ in range(1)]
                        print(f'{Yellow}Reference_number:{Reset}' +
                              ' ' + str(Reference_number))
                        print(f'{Yellow}PIN:{Reset}' + ' ' + create_pin)
                        print(f'{Green}Transection Successfull{Reset}')
                    else:
                        print(f'{Red}ERROR: Enter four digit code{Reset}')
                else:
                    print(f'{Red}ERROR{Reset}')

        # ON THIS CODE WE SEND MONEY TO SOMEONES BANK ACCOUNT AND YOU HAVE TO PROVIDE A NAME AND ACCOUNT NUMBER
        # AND PROVIDE ONLY A NAME OR SURNAME AND IF BOTH DON'T PUT A SPACE IN BETWEEN
            elif message3 == f'{Cyan}Pay beneficiary{Reset}':
                Enter_name = input(f'{Purple}Enter name: {Reset}')
                if Enter_name.isalpha():
                    account_no = input(f'{Purple}Account Number: {Reset}')
                    if account_no.isdigit() and len(account_no) == 10:
                        Amount2 = input(f'{Purple}Enter amount: {Reset}R')
                        if Amount2.isdigit() and int(Amount2) >= 10 and int(Amount2) <= 10000:
                            print(f'{Green}Transection Successfull{Reset}')
                        else:
                            print(f'{Red}ERROR{Reset}')
                    else:
                        print(f'{Red}ERROR{Reset}')
                else:
                    print(f'{Red}ERROR{Reset}')

        # ON THIS CODE WE ARE GOING TO BUT EITHER AITIME, DATA OR VOICE
        # YOU HAVE TO CHOOSE A CORRECT OPTION
        # FOR ALL ENTER THE AMOUNT FROM R5 TO R1000
            elif message3 == f'{Cyan}Buy Airtime, Data, Voice{Reset}':
                print(f'{Green}Product type{Reset}')
                print(
                    f"1: {Yellow}Airtime{Reset} \n2: {Yellow}Data{Reset} \n3: {Yellow}Voice{Reset}")
                print(' ')
                OPTION2 = input(f'{Cyan}option: {Reset}')
                OPTION2 = int(OPTION2)
                if OPTION2 == 1:
                    print(f'{Cyan}Airtime{Reset}')
                    Amount3 = input(f'{Purple}Enter amount: {Reset}R')
                    if int(Amount3) >= 5 and int(Amount3) <= 1000:
                        Airtime_voucher = [random.randint(
                            1000, 9999) for _ in range(4)]
                        print(f'{Yellow}Airtime_voucher:{Reset}' +
                              ' ' + str(Airtime_voucher))
                        print(f'{Green}Transection Successfull{Reset}')
                    else:
                        print(f'{Red}ERROR{Reset}')
                elif OPTION2 == 2:
                    print(f'{Cyan}Data{Reset}')
                    Amount3 = input(f'{Purple}Enter amount: {Reset}R')
                    Data_voucher = [random.randint(
                        1000, 9999) for _ in range(4)]
                    print(f'{Yellow}Data_voucher:{Reset}' +
                          ' ' + str(Data_voucher))
                    print(f'{Green}Transection Successfull{Reset}')
                elif OPTION2 == 3:
                    print(f'{Cyan}Voice{Reset}')
                    Amount3 = input(f'{Purple}Enter amount: {Reset}R')
                    Voice_voucher = [random.randint(
                        1000, 9999) for _ in range(4)]
                    print(f'{Yellow}Voice_voucher:{Reset}' +
                          ' ' + str(Voice_voucher))
                    print(f'{Green}Transection Successfull{Reset}')
                else:
                    print(f'{Red}ERROR{Reset}')

        # ON THIS CODE WE BUY VOUCHER TO PLAY BATWAY etc.
            elif message3 == f'{Cyan}Buy Voucher{Reset}':
                print(f'{Green}Product type{Reset}')
                print(
                    f"1: {Yellow}OTT{Reset} \n2: {Yellow}Hollyhood{Reset} \n3: {Yellow}one voucher{Reset}")
                print(' ')
                OPTION3 = input(f'{Cyan}option: {Reset}')
                OPTION3 = int(OPTION3)
                if OPTION3 == 1:
                    print(f'{Cyan}OTT Voucher{Reset}')
                    Amount4 = input(f'{Purple}Enter amount: {Reset}R')
                    Amount4 = int(Amount4)
                    if Amount4 >= 5 and Amount4 <= 1000:
                        Ott_voucher = [random.randint(
                            1000, 9999) for _ in range(4)]
                        print(f'{Yellow}Ott_voucher:{Reset}' +
                              ' ' + str(Ott_voucher))
                        print(f'{Green}Transection Successfull{Reset}')
                    else:
                        print(f'{Red}ERROR{Reset}')
                elif OPTION3 == 2:
                    print(f'{Cyan}Hollyhood{Reset}')
                    Amount3 = input(f'{Purple}Enter amount: {Reset}R')
                    Amount3 = int(Amount3)
                    if Amount3 >= 5 and Amount3 <= 1000:
                        Hollyhood_voucher = [
                            random.randint(1000, 9999) for _ in range(4)]
                        print(f'{Yellow}Hollyhood_voucher:{Reset}' +
                              ' ' + str(Hollyhood_voucher))
                        print(f'{Green}Transection Successfull{Reset}')
                    else:
                        print(f'{Red}ERROR{Reset}')
                elif OPTION3 == 3:
                    print(f'{Cyan}One voucher{Reset}')
                    Amount3 = input(f'{Purple}Enter amount: {Reset}R')
                    Amount3 = int(Amount3)
                    if Amount3 >= 5 and Amount3 <= 1000:
                        One_voucher = [random.randint(
                            1000, 9999) for _ in range(4)]
                        print(f'{Yellow}One voucher:{Reset}' +
                              ' ' + str(One_voucher))
                        print(f'{Green}Transection Successfull{Reset}')
                    else:
                        print(f'{Red}ERROR{Reset}')
                else:
                    print(f'{Red}ERROR{Reset}')

        # ON THIS CODE WE BUY ELECTRICITY
            elif message3 == f'{Cyan}Buy electricity{Reset}':
                meter_number = input(f'{Purple}meter number: {Reset}')
                if not meter_number.isdigit() or not len(meter_number) == 11:
                    print(f'{Red}ERROR Enter 11 digit code')
                else:
                    elec_amount = input(f'{Purple}Amount: {Reset}R')
                    elec_voucher = [random.randint(
                        1000, 9999) for _ in range(5)]
                    print(f'{Yellow}electricity voucher:{Reset}' +
                          ' ' + str(elec_voucher))
                    print(f'{Green}Transection Successfull{Reset}')
else:
    print(f'{Red}ERROR: Invalid PIN{Reset}')
    print(f'{Red}enter five digits numbers{Reset}')
