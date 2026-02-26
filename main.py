choice = ('euro', 'dollars','pound')


while True:
    actual_currency = input("what is your actual currency: ").lower()
    if actual_currency not in choice:
        print("Please enter either euro or dollars or pound")
        continue
    else:
        if actual_currency == "euro":
            amount = float(input("Enter amount to convert: "))
            currency = input("Enter currency to convert(dollars/pound): ").lower()
            if currency == "pound":
                currency= amount * 0.88
                print(f"{amount} euros converted in pounds is: {currency} pounds")
            elif currency == "dollars":
                currency = amount * 1.16
                print(f"{amount} euros converted in dollars is: {currency} dollars")

        elif actual_currency == "dollars":
            amount = float(input("Enter amount to convert: "))
            currency = input("Enter currency to convert(euro/pound): ").lower()
            if currency == "pound":
                currency = amount * 0.76
                print(f"{amount} dollars converted in pounds is: {currency} pounds")
            elif currency == "euro":
                currency = amount * 0.86
                print(f"{amount} dollars  converted in euros is: {currency} euros")

        elif actual_currency == "pound":
            amount = float(input("Enter amount to convert: "))
            currency = input("Enter currency to convert(euro/dollars): ").lower()
            if currency == "euro":
                currency = amount * 1.14
                print(f"{amount} pound converted in euro is: {currency} euro")
            elif currency == "dollars":
                currency = amount * 1.31
                print(f"{amount} pound converted in dollars is: {currency} dollars")

    change_currency = input("Do you want to change your current currency? (y/n): ").lower()
    if change_currency == "n":
        break
