class CommerceSenseException(Exception):
    pass


class ItemNotFoundError(CommerceSenseException):
    pass


class DuplicateItemError(CommerceSenseException):
    pass


class Item:
    def __init__(self, name: str, quantity: int, price: float):
        self.name = name
        self.quantity = quantity
        self.price = price

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int):
        if int(value) < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity = int(value)

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if float(value) < 0:
            raise ValueError("Price cannot be negative")
        self._price = float(value)

    def __repr__(self) -> str:
        return str({'name': self.name, 'quantity': self.quantity, 'price': self.price})


class Inventory:
    def __init__(self):
        self._items = {}

    def add_item(self, item: Item):
        key = item.name.lower()
        if key in self._items:
            raise DuplicateItemError()
        self._items[key] = item

    def get_item(self, name: str) -> Item:
        key = name.lower()
        if key not in self._items:
            raise ItemNotFoundError()
        return self._items[key]

    def remove_item(self, name: str):
        key = name.lower()
        if key not in self._items:
            raise ItemNotFoundError()
        del self._items[key]

    def rename_item(self, old_name: str, new_name: str):
        old_key = old_name.lower()
        new_key = new_name.lower()
        if old_key not in self._items:
            raise ItemNotFoundError()
        if new_key in self._items and old_key != new_key:
            raise DuplicateItemError()
        item = self._items.pop(old_key)
        item.name = new_name
        self._items[new_key] = item

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items.values())

    def __contains__(self, name: str) -> bool:
        return name.lower() in self._items

    def display_table(self):
        col_name = max(max((len(item.name) for item in self._items.values()), default=9), 9)
        col_quant = 16
        col_price = 14
        border = f"+-{'-' * col_name}-+-{'-' * col_quant}-+-{'-' * col_price}-+"
        print(border)
        print(f"| {'Item Name':<{col_name}} | {'Quantity (Units)':<{col_quant}} | {'Price (Rupees)':<{col_price}} |")
        print(border)
        for item in self._items.values():
            print(f"| {item.name:<{col_name}} | {item.quantity:<{col_quant}} | Rs. {item.price:<{col_price - 4}.2f} |")
        print(border)


class Cart:
    def __init__(self):
        self._items = []

    def add(self, item: Item, quantity: int):
        self._items.append((item, quantity))

    @property
    def total_count(self) -> int:
        return sum(q for _, q in self._items)

    @property
    def total_pay(self) -> float:
        return sum(item.price * q for item, q in self._items)

    def checkout(self):
        pay = self.total_pay
        gst = pay * 0.18
        return self.total_count, pay, gst, pay + gst

    def clear(self):
        self._items.clear()


class CommerceSenseApp:
    def __init__(self):
        self.inventory = Inventory()
        self.cart = Cart()

    def _input_int(self, prompt: str) -> int:
        while True:
            try:
                val = int(input(prompt))
                if val < 0:
                    print("Value cannot be negative. Try again.")
                    continue
                return val
            except ValueError:
                print("Invalid input format. Please enter a valid number.")

    def _input_float(self, prompt: str) -> float:
        while True:
            try:
                val = float(input(prompt))
                if val < 0:
                    print("Value cannot be negative. Try again.")
                    continue
                return val
            except ValueError:
                print("Invalid input format. Please enter a valid decimal number.")

    def run(self):
        print("\n")
        print("...........Loading CommerceSense...........")
        print("\n")
        print("Welcome, Manager!")
        self.run_manager_console()

    def run_manager_console(self):
        defbanner = '------------------Scanning stock, just a sec------------------\n'
        while True:
            input('\nPress Enter to continue.')
            print('\n------------------Welcome to the Manager Console------------------')
            print('1. View items in stock\n2. Add items for sale\n3. Search for an item in stock \n4. Edit items\n5. Exit Manager Console and enter Consumer mode')
            choice = input('\nEnter the function of your choice: ')
            
            if choice == '1':
                print(defbanner)
                print('The number of items in stock are : ', len(self.inventory))
                if len(self.inventory) > 0:
                    print('\nHere are all the items available in stock at the supermarket:\n')
                    self.inventory.display_table()
                else:
                    print("\nIt seems there are no items in stock.")

            elif choice == '2':
                tag2 = 'yes'
                while tag2 == 'yes':
                    print(defbanner)
                    print('To add an item, fill in the form: ')
                    name = input('Item name: ')
                    if name in self.inventory:
                        print("\nSorry, adding a duplicate record is not possible.\nTo make changes to this item, please use the 'Edit Item' option in the Manager Console Menu.")
                        tag2 = input("\nDo you want to add more items? (Yes/No): ").lower()
                    else:
                        quantity = self._input_int("Enter quantity in figures: ")
                        price = self._input_float("Enter price (per unit quantity) in Rupees: ")
                        self.inventory.add_item(Item(name, quantity, price))
                        print("\nThe item record was added.")
                        tag2 = input("Do you want to add more items? (Yes/No): ").lower()

            elif choice == '3':
                find_item = input("\nEnter the item's name to search in Supermarket's stock : ")
                print(defbanner)
                try:
                    item = self.inventory.get_item(find_item)
                    print('\nThe item named ', find_item, ' is displayed below with its details:')
                    print(item)
                except ItemNotFoundError:
                    print('Item not found in stock.')

            elif choice == '4':
                print(defbanner)
                item_name = input('\nEnter the name of the item that you want to edit : ')
                try:
                    item = self.inventory.get_item(item_name)
                    print('\nHere are the current details of ', item_name)
                    print(item)
                    ask1 = input("\nDo you want to delete or edit this record? (Del/Edit): ")
                    if ask1.lower() in ('del', 'delete'):
                        self.inventory.remove_item(item.name)
                        print("Item record successfully deleted.")
                    else:
                        print("Update the record:")
                        namebuffer = input('New Item name: ')
                        if namebuffer in self.inventory:
                            existing = self.inventory.get_item(namebuffer)
                            print("\nIMPORTANT!: Existing record with the same name was found.\nTo prevent duplication of item records, CommerceSense will make changes to this record:")
                            print(existing)
                            print('\n!!! Please make edits to this record accordingly.\n')
                            existing.quantity = self._input_int('New Item quantity in figures: ')
                            existing.price = self._input_float('New Price in Rupees (in figures): ')
                            print('\nItem has been successfully updated.\n\nHere\'s the updated record: ')
                            print(existing)
                        else:
                            self.inventory.rename_item(item.name, namebuffer)
                            item.quantity = self._input_int('New Item quantity in figures: ')
                            item.price = self._input_float('New Price in Rupees (in figures): ')
                            print('\nItem has been successfully updated.\n\nHere\'s the updated record: ')
                            print(item)
                except ItemNotFoundError:
                    print('Item not found in stock.')

            elif choice == '5':
                print("\n...........Closing Manager Console...........\n")
                print("   See you later! :)")
                print("\n\n...Switching to Customer mode. Hold on for a sec...\n\n")
                self.run_customer_console()
                break
            else:
                print("Invalid Choice. Try again.")

    def run_customer_console(self):
        defbanner = '------------------Scanning stock, just a sec------------------\n'
        print("\nWelcome, Customer!")
        while True:
            input('\nPress Enter to continue.')
            print('\n------------------Welcome to the Supermarket!------------------')
            print('1. View items in stock\n2. Search for an item in stock\n3. Purchase items in stock\n4. Finish your purchase\n5. Exit CommerceSense')
            choice = input('\nEnter the function of your choice : ')

            if choice == '1':
                print(defbanner)
                print('The number of items in stock are : ', len(self.inventory))
                if len(self.inventory) > 0:
                    print('\nHere are all the items available in stock at the supermarket:\n')
                    self.inventory.display_table()
                else:
                    print("\nSorry, it seems there are no items in stock.")

            elif choice == '2':
                find_item = input("\nEnter the item's name to search in Supermarket's stock : ")
                print(defbanner)
                try:
                    item = self.inventory.get_item(find_item)
                    print('\nThe item named ', find_item, ' is displayed below with its details:')
                    print(item)
                except ItemNotFoundError:
                    print('Sorry, it seems this item is not in stock.')

            elif choice == '3':
                print(defbanner)
                if len(self.inventory) == 0:
                    print("\nSorry, there seems to be no item in stock.")
                else:
                    self.inventory.display_table()
                    
                    contshop = "yes"
                    while contshop.lower() == "yes":
                        purchase_item = input('\nWhich item do you want to purchase? Enter name (or type "cancel" to stop): ')
                        if purchase_item.lower() in ('cancel', 'exit'):
                            break
                        if purchase_item not in self.inventory:
                            print("Sorry, this item is not in stock. Try later.")
                            break
                        else:
                            item = self.inventory.get_item(purchase_item)
                            purchase_quant = self._input_int("How much do you want? Enter quantity: ")
                            if item.quantity >= purchase_quant:
                                print('\n', purchase_quant, item.name, "(s) worth Rs.", item.price * purchase_quant, 'were added to your cart.')
                                self.cart.add(item, purchase_quant)
                                item.quantity -= purchase_quant
                                contshop = input("\nDo you want to continue shopping? (Yes/No): ")
                            else:
                                print('\nKeep in mind that the item is either out of stock or insufficient. :(  Come back later.')

            elif choice == '4':
                if self.cart.total_count == 0:
                    print("\nYour cart is empty. Please add items to your cart first!")
                else:
                    count, paycount, gst, total = self.cart.checkout()
                    print("\nYou've bought", count, "items worth Rs.", paycount, "\n\n! Please note a GST of 18% will be levied on this purchase.")
                    print("\n\n***Please pay Rs.", total, "at the counter.***")
                    print("\n\nThank you for purchasing from our Supermarket.\n   See you next time! :)")
                    self.cart.clear()

            elif choice == '5':
                print('\nAll data has been deleted. To power your business the next time, restart CommerceSense.\n   :) Bye!\n\n------------------Exiting CommerceSense------------------')
                break
            else:
                print("\nUh-oh :0\n\n   That was an invalid option.\nNo problem, try again.")


if __name__ == '__main__':
    app = CommerceSenseApp()
    app.run()
