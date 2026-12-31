ch = input("Enter an uppercase character: ")

match ch:
    case 'A' | 'E' | 'I' | 'O' | 'U':
        print("It is a vowel")

    case _:
        print("It is a consonant")