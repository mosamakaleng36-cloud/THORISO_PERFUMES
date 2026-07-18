Yellow = "\033[93m"
Red = "\033[91m"
Blue = "\033[94m"
Green = "\033[92m"
Purple = "\033[95m"
Cyan = "\033[96m"
Reset = "\033[0m"

print(' ')
print(f'{Green}Unit Converter{Reset}')
print(f'1: {Yellow}Mass{Reset} \n2: {Yellow}Distance{Reset} \n3: {Yellow}Volume{Reset}')
print(' ')

OPTION = input(f'{Blue}option: {Reset}')
if not OPTION.isdigit() or not len(OPTION) == 1:
    option = print(f'{Red}ERROR: choose a value from 1 to 3{Reset}')
else:
    option = int(OPTION)
    if option == 1:
        message1 = f'{Purple}Mass: kg or g{Reset}'
        print(message1)
        if message1 == f'{Purple}Mass: kg or g{Reset}':
            option1 = input(f'{Purple}mass in: {Reset}')
            if option1 == 'kg' or option1 == 'Kg':
                message2 = f'{Green}Convert kilograms to grams{Reset}'
            elif option1 == 'g':
                message2 = f'{Green}Convert grams to kilograms{Reset}'
            else:
                message2 = f'{Red}ERROR: Enter kg or g{Reset}'
            print(message2)
            if message2 == f'{Green}Convert kilograms to grams{Reset}':
                option2 = input(f'{Yellow}Kg: {Reset}')
                if option2.replace('.', '', 9).isnumeric():
                    kg = float(option2)
                    g = kg * 1000
                    g = round(g, 2)
                    print(f'{Yellow}g: {Reset}' + str(g))
                    print(str(kg) + '' + "kg" ' ' +
                          "=" ' ' + str(g) + '' + "g")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            elif message2 == f'{Green}Convert grams to kilograms{Reset}':
                option2 = input(f'{Yellow}g: {Reset}')
                if option2.replace('.', '', 9).isnumeric():
                    g = float(option2)
                    kg = g / 1000
                    kg = round(kg, 2)
                    print(f'{Yellow}kg: {Reset}' + str(g))
                    print(str(g) + '' + "g" ' ' +
                          "=" ' ' + str(kg) + '' + "kg")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            else:
                print(f'{Red}ERROR{Reset}')
    elif option == 2:
        message1 = f'{Purple}Distance: mm or cm or m{Reset}'
        print(message1)
        print(f'mm: {Yellow}Millimeters to Centimeters{Reset} \nMM: {Yellow}Millimeters to Meters{Reset} \ncm: {Yellow}Centimeters to Millimeters{Reset} \nCM: {Yellow}Centimeters to Meters{Reset} \nm: {Yellow}Meters to Millimeters{Reset} \nM: {Yellow}Meters to Centimeters{Reset}')
        print(' ')
        if message1 == f'{Purple}Distance: mm or cm or m{Reset}':
            option3 = input(f'{Purple}distance in: {Reset}')
            if option3 == 'mm':
                message3 = f'{Green}Convert Millimeters to Centimeters{Reset}'
            elif option3 == 'MM':
                message3 = f'{Green}Convert Millimeters to Meters{Reset}'
            elif option3 == 'cm':
                message3 = f'{Green}Convert Centimeters to Millimeters{Reset}'
            elif option3 == 'CM':
                message3 = f'{Green}Convert Centimeter to Meters{Reset}'
            elif option3 == 'm':
                message3 = f'{Green}Convert Meters to Millimeters{Reset}'
            elif option3 == 'M':
                message3 = f'{Green}Convert Meters to Centimeters{Reset}'
            else:
                message3 = f'{Red}ERROR: Enter mm, MM, cm, CM, m or M{Reset}'
            print(message3)
            if message3 == f'{Green}Convert Millimeters to Centimeters{Reset}':
                option4 = input(f'{Yellow}mm: {Reset}')
                if option4.replace('.', '', 9).isnumeric():
                    mm = float(option4)
                    cm = mm / 10
                    cm = round(cm, 2)
                    print(f'{Yellow}cm: {Reset}' + str(cm))
                    print(str(mm) + '' + "mm" ' ' +
                          "=" ' ' + str(cm) + '' + "cm")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            elif message3 == f'{Green}Convert Millimeters to Meters{Reset}':
                option4 = input(f'{Yellow}MM: {Reset}')
                if option4.replace('.', '', 9).isnumeric():
                    MM = float(option4)
                    M = MM / 1000
                    M = round(M, 2)
                    print(f'{Yellow}M: {Reset}' + str(M))
                    print(str(MM) + '' + "mm" ' ' +
                          "=" ' ' + str(M) + '' + "m")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            elif message3 == f'{Green}Convert Centimeters to Millimeters{Reset}':
                option4 = input(f'{Yellow}cm: {Reset}')
                if option4.replace('.', '', 9).isnumeric():
                    cm = float(option4)
                    mm = cm * 10
                    mm = round(mm, 2)
                    print(f'{Yellow}mm: {Reset}' + str(mm))
                    print(str(cm) + '' + "cm" ' ' +
                          "=" ' ' + str(mm) + '' + "mm")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            elif message3 == f'{Green}Convert Centimeter to Meters{Reset}':
                option4 = input(f'{Yellow}CM: {Reset}')
                if option4.replace('.', '', 9).isnumeric():
                    CM = float(option4)
                    M = CM / 100
                    M = round(M, 2)
                    print(f'{Yellow}M: {Reset}' + str(M))
                    print(str(CM) + '' + "cm" ' ' +
                          "=" ' ' + str(M) + '' + "m")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            elif message3 == f'{Green}Convert Meters to Millimeters{Reset}':
                option4 = input(f'{Yellow}m: {Reset}')
                if option4.replace('.', '', 9).isnumeric():
                    m = float(option4)
                    mm = m * 1000
                    mm = round(mm, 2)
                    print(f'{Yellow}mm: {Reset}' + str(mm))
                    print(str(m) + '' + "m" ' ' +
                          "=" ' ' + str(mm) + '' + "mm")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            elif message3 == f'{Green}Convert Meters to Centimeters{Reset}':
                option4 = input(f'{Yellow}M: {Reset}')
                if option4.replace('.', '', 9).isnumeric():
                    M = float(option4)
                    CM = M * 100
                    CM = round(CM, 2)
                    print(f'{Yellow}CM: {Reset}' + str(CM))
                    print(str(M) + '' + "m" ' ' +
                          "=" ' ' + str(CM) + '' + "cm")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            else:
                option4 = print(f'{Red}ERROR{Reset}')
    elif option == 3:
        message1 = f'{Purple}Volume: ml or L{Reset}'
        print(message1)
        if message1 == f'{Purple}Volume: ml or L{Reset}':
            option5 = input(f'{Purple}mass in: {Reset}')
            if option5 == 'ml' or option5 == 'ML':
                message4 = f'{Green}Convert Millilitres to Litres{Reset}'
            elif option5 == 'l' or option5 == 'L':
                message4 = f'{Green}Convert Litres to MillieLitres{Reset}'
            else:
                message4 = f'{Red}ERROR: Enter kg or g{Reset}'
            print(message4)
            if message4 == f'{Green}Convert Millilitres to Litres{Reset}':
                option6 = input(f'{Yellow}ml: {Reset}')
                if option6.replace('.', '', 9).isnumeric():
                    ml = float(option6)
                    l = ml / 1000
                    l = round(l, 2)
                    print(f'{Yellow}l: {Reset}' + str(l))
                    print(str(ml) + '' + "mL" ' ' +
                          "=" ' ' + str(l) + '' + "L")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            elif message4 == f'{Green}Convert Litres to MillieLitres{Reset}':
                option6 = input(f'{Yellow}L: {Reset}')
                if option6.replace('.', '', 9).isnumeric():
                    L = float(option6)
                    ml = L * 1000
                    ml = round(ml, 2)
                    print(f'{Yellow}ml: {Reset}' + str(ml))
                    print(str(L) + '' + "L" ' ' +
                          "=" ' ' + str(ml) + '' + "mL")
                    print(' ')
                else:
                    print(f'{Red}ERROR{Reset}')
            else:
                print(f'{Red}ERROR{Reset}')
    else:
        message1 = f'{Red}ERROR{Reset}'
        print(message1)
        print(' ')
