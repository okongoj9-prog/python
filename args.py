#*args = allows you to pass multiple non-key arguments
# **kwags = allows you to pass multiple key words arguments
#           * unpacking operator
#             1.Positional 2. defualt 3.Keyword 4.Arritrary

def add(*args):
    total = 0
    for arg in args:
        total += arg
    return total
print(add(1,2,3))

def display_name(*names):
    for name in names:
        print(name, end=" ")
display_name("Dr.", "Ken", "Wafula")

def cars(*cars):
    for car in cars:
        print(car, end=" ")
cars("BMW", "Mercedes", "Audi")

def print_adress(**kwags):
    for key,value in kwags.items():
        print(f"{key}: {value}")

print_adress(street="123 Fake St.",
             city="Detroit",
             state="MI",
             zip="5435")

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    if "apt" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    elif "poBox" in kwargs:
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('poBox')}")
    else:
        print(f"{kwargs.get('street')}")

    print(f"{kwargs.get('city')} {kwargs.get('state')}, {kwargs.get('zip')}")

shipping_label("Dr", "Spongebob", "Squarepants", "III",
               street="123 Fake St.",
               poBox="PO BOX #1000",
               city="Detriot",
               state="MI",
               zip="23445")


def hotel_menu(*menus, **price):
    for menu in menus:
        print(menu, end=" ")
    print()

    if "pizza" in price:
        print(f"{price.get('pizza')} {price.get('pizza')}")
    elif "hotdog" in price:
        print(f"{price.get('hotdog')}")
    elif "cake" in price:
            print(f"{price.get('cake')}")
    elif "mandazi" in price:
            print(f"{price.get('mandazi')}")
    else:
        print(f"{price.get('chapati')}")

    print(f"{price.get('pizza')} {price.get('cake')}")

hotel_menu("This is the plazza hotel",
           pizza="sh200",
           hotdog="sh245",
           chapati="sh456",
           cake="sh230",
           mandazi="sh345")