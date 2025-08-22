#Nicholas Boecker
#Cis261 Invoice line-item calculator 

print('The Invoice Line Item Caclulator\n')

def get_price():
    while True:
        try:
            price = float(input('Enter price:  '))
            return price
        except ValueError:
            print('Invalid Decimal number, Please try again')

def get_quantity():
    while True:
        try:
            quantity = int(input('Enter quantity:  '))
            return quantity
        except ValueError:
            print('Invalid integer, try again')


def main():
    while True:
        price = get_price()
        quantity = get_quantity()

        total = price * quantity

        print()
        print(f"PRICE:   {price: .2f}")
        print(f"QUANTITY:   {quantity}")
        print(f"TOTAL:   {total: .2f}")
        print()

        another_item = input('Enter another item? (y/n):   ')

        if another_item != 'y':
            break

    print('Bye!')

if __name__ == '__main__':
    main()