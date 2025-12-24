from abc import ABC

class User(ABC):
    def __init__(self,name,email,phone,address):
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address

class Order:
    def __init__(self):
        self.orders = {}
    def add_order(self,item):
        if item in self.orders:
            self.orders[item] += item.quantity
        else:
            self.orders[item] = item.quantity
    def total_price(self):
        return sum(item.price * quantity for item,quantity in self.orders.items())
    def clear(self):
        self.orders = {}

class Customer(User):
    def __init__(self, name, email, phone, address, wallet, id):
        self.cart = Order()
        self.wallet = wallet
        self.id = id
        super().__init__(name, email, phone, address)
    def add_funds(self, amount):
        if amount > 0:
            self.wallet += amount
            print(f'Amount added!! Present amount:{self.wallet}')
        else:
            print('Amount less than 0')
    def view_menu(self,restaurant):
        restaurant.view_items()
    def place_order(self,restaurant,item_name,quantity):
        item = restaurant.find_item(item_name)
        if item:
            cost = item.price*quantity
            if self.wallet >= cost:
                if item.quantity >= quantity:
                    item.quantity = quantity
                    self.cart.add_order(item)
                    self.wallet -= item.price
                    print('Item placed')
                else:
                    print('Item quantity exceeded!!!')
            else:
                print('Not enough money!!!')
        else:
            print('Item not found')
    def view_orders(self):
        print('***Ordered Menu***')
        for item,quantity in self.cart.orders.items():
            print(f'Name:{item.name}\tPrice:{item.price}\tQuantity:{quantity}')
        print(f"Total price:{self.cart.total_price()} tk")

class Admin(User):
    def __init__(self, name, email, phone, address):
        super().__init__(name, email, phone, address)
    def add_new_item(self,restaurant,item):
        restaurant.add_item(item)
    def remove_item(self,restaurant,item):
        restaurant.remove_item(item)
    def view_menu(self,restaurant):
        restaurant.view_items()
    def add_customer(self, restaurant, customer):
        restaurant.add_customer(customer)
        print(f'Customer {customer.name} added...')
    def view_customers(self,restaurant):
        print('---Customer List----')
        restaurant.view_customers()
    def remove_customer(self,restaurant,customer_name):
        restaurant.remove_employee(customer_name)
    def update_price(self, restaurent, new_price, item_name):
        item = restaurent.find_item(item_name)
        if item:
            item.price = new_price
            print('Price Updated')
        else:
            print('Item not found!!!')

class Restaurant:
    def __init__(self,name):
        self.name = name
        # self.customers = []
        self.items = []
    def add_item(self,item):
        self.items.append(item)
    def find_item(self,item_name):
        for item in self.items:
            if item.name.lower() == item_name.lower():
                return item
        return None
    def remove_item(self,item_name):
        item = self.find_item(item_name)
        if item:
            self.items.remove(item)
            print('Item deleted')
        else:
            print('Item not found')
    def view_items(self):
        print('***Available items***')
        for item in self.items:
            print(f'Name:{item.name}\tPrice:{item.price}\tQuantity:{item.quantity}')

class FoodItem:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

customers = {} # {email:{password:customer(object)}}
admins = {} # {email:password:admin(object)}
chillox = Restaurant('Chillox')
def customer_menu(customer):
    while True:
        print(f'Welcome {customer.name}!!')
        print('1. View all items')
        print('2. Place Order')
        print('3. View Orders')
        print('4. Add funds in wallet')
        print('5. Exit')
        op = int(input('Choose an option: '))
        if op == 1:
            customer.view_menu(chillox)
        elif op == 2:
            item_name = input('Enter item name: ')
            quantity = int(input('Enter quantity: '))
            customer.place_order(chillox,item_name,quantity)
        elif op == 3:
            customer.view_orders()
        elif op == 4:
            amount = int(input('Enter amount to add in wallet: '))
            customer.add_funds(amount)
        elif op == 5:
            break
        else:
            print(f'Invalid option!!!')

def admin_menu(admin):
    while True:
        print(f'Welcome {admin.name}!!')
        print('1. Add new item')
        print('2. Remove item')
        print('3. View Menu')
        print('4. Add new customer')
        print('5. Remove customer')
        print('6. View customers list')
        print('7. Update price')
        print('8. Exit')
        op = int(input('Choose an option: '))
        if op == 1:
            name = input('Enter item name: ')
            price = int(input('Enter price: '))
            quantity = int(input('Quantity: '))
            item = FoodItem(name=name,price=price,quantity=quantity)
            admin.add_new_item(chillox,item)
        elif op == 2:
            item_name = input('Enter item name: ')
            admin.remove_item(chillox,item_name)
        elif op == 3:
            admin.view_menu(chillox)
        elif op == 4:
            register_customer()
        elif op == 5:
            email = input('Enter customer email to remove: ')
            if email in customers:
                del customers[email]
        elif op == 6:
            for key,value in customers.items():
                customer_id = value['customer'].id
                customer_name = value['customer'].name
                print(f'Email:{key}\tCustomer ID:{customer_id}\tName:{customer_name}')
        elif op == 7:
            item_name = input('Enter item name: ')
            new_price = int(input('Enter new price: '))
            admin.update_price(chillox,new_price,item_name)
        elif op == 8:
            break
        else:
            print(f'Invalid option!!!')

def register_customer():
    email = input('Enter email address: ')
    if email in customers:
        print('This account already registered!! TRY TO LOGIN')
        return
    name = input('Enter your name: ')
    address = input('Enter address: ')
    phone = input('Enter phone: ')
    wallet = int(input('Enter initial wallet amount: '))
    id = input('Enter an unique ID: ')
    password = input('Enter a strong password: ')
    customer = Customer(name=name,email=email,address=address,phone=phone,wallet=wallet,id=id)
    customers[email] = {'password':password, 'customer':customer}
    print('Customer Registration Successful!!!')

def register_admin():
    email = input('Enter email address: ')
    if email in admins:
        print('This account already registered!! TRY TO LOGIN')
        return
    name = input('Enter your name: ')
    address = input('Enter address: ')
    phone = input('Enter phone: ')
    password = input('Enter a strong password: ')
    admin = Admin(name=name,email=email,address=address,phone=phone)
    admins[email] = {'password':password, 'admin': admin}
    print('Admin Registration Successful!!!')

def login():
    email = input('Enter email address: ')
    password = input('Enter password: ')
    if email in customers and customers[email]['password'] == password:
        print('Successfully Logged in Customer Panel!!!')
        customer_menu(customers[email]['customer'])
    if email in admins and admins[email]['password'] == password:
        print('Successfully Logged in Admin Panel!!!')
        admin_menu(admins[email]['admin'])
    else:
        print('Invalid email or password')

def system():
    while True:
        print('---Restaurant Management System---')
        print('Press 1 for sign up as Admin')
        print('Press 2 for Admin Login')
        print('Press 3 for Customer Login')
        print('Press 4 for Exit')
        op = int(input('Choose an option: '))
        if op == 1:
            register_admin()
        elif op == 2:
            login()
        elif op == 3:
            login()
        elif op == 4:
            print('Exiting from system')
            break
        else:
            print(f'Invalid option!!!')
system()