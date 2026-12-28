"""Hotel Kipii: a console program for guest check-in, room rent, food orders and billing."""

from datetime import date

ROOMS = {
    1: ("Class A", 4000),
    2: ("Class B", 3000),
    3: ("Class C", 2000),
    4: ("Class D", 1000),
}

MENU = {
    1: ("Dessert", 100),
    2: ("Drinks", 50),
    3: ("Breakfast", 90),
    4: ("Lunch", 110),
    5: ("Dinner", 150),
}

SERVICE_CHARGE = 1000


class Booking:
    """One guest's stay, from check-in to the final bill."""

    def __init__(self, room_number, name, address, check_in, check_out):
        if check_out <= check_in:
            raise ValueError("The check-out date must be after the check-in date.")
        self.room_number = room_number
        self.name = name
        self.address = address
        self.check_in = check_in
        self.check_out = check_out
        self.room = None
        self.food_total = 0

    @property
    def nights(self):
        return (self.check_out - self.check_in).days

    @property
    def room_total(self):
        if self.room is None:
            return 0
        return ROOMS[self.room][1] * self.nights

    @property
    def subtotal(self):
        return self.room_total + self.food_total

    @property
    def grand_total(self):
        return self.subtotal + SERVICE_CHARGE

    def choose_room(self, choice):
        if choice not in ROOMS:
            raise ValueError("That room class isn't on the list.")
        self.room = choice

    def order_food(self, choice, quantity):
        if choice not in MENU:
            raise ValueError("That item isn't on the menu.")
        if quantity < 1:
            raise ValueError("The quantity must be at least 1.")
        cost = MENU[choice][1] * quantity
        self.food_total += cost
        return cost

    def bill(self):
        room = ROOMS[self.room][0] if self.room else "Not chosen"
        return "\n".join([
            "**** TOTAL BILL ****",
            f"Name:            {self.name}",
            f"Address:         {self.address}",
            f"Check-in:        {self.check_in}",
            f"Check-out:       {self.check_out} (nights: {self.nights})",
            f"Room number:     {self.room_number}",
            f"Room class:      {room}",
            f"Room rent:       {self.room_total:,}",
            f"Food:            {self.food_total:,}",
            f"Subtotal:        {self.subtotal:,}",
            f"Service charge:  {SERVICE_CHARGE:,}",
            f"Grand total:     {self.grand_total:,}",
        ])


def ask_number(question):
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please enter a whole number.")


def ask_date(question):
    while True:
        try:
            return date.fromisoformat(input(question).strip())
        except ValueError:
            print("Please enter the date as YYYY-MM-DD, for example 2026-10-31.")


def check_in(room_number):
    name = input("Full name: ").strip()
    address = input("Address: ").strip()
    while True:
        try:
            booking = Booking(room_number, name, address,
                              ask_date("Check-in date (YYYY-MM-DD): "),
                              ask_date("Check-out date (YYYY-MM-DD): "))
        except ValueError as error:
            print(error)
        else:
            print(f"Welcome, {name}. Your room number is {room_number}.")
            return booking


def choose_room(booking):
    print("\nRooms (price per night)")
    for number, (label, price) in ROOMS.items():
        print(f"{number}. {label}: {price:,}")
    booking.choose_room(ask_number("Room class: "))
    print(f"Room rent for {booking.nights} night(s): {booking.room_total:,}")


def order_food(booking):
    print("\nMenu")
    for number, (label, price) in MENU.items():
        print(f"{number}. {label}: {price:,}")
    choice = ask_number("Item: ")
    cost = booking.order_food(choice, ask_number("Quantity: "))
    print(f"Added {MENU[choice][0]}: {cost:,}")


def main():
    print("*** WELCOME TO HOTEL KIPII ***")
    booking = None
    next_room = 1
    while True:
        print("\n1. New guest\n2. Choose a room\n3. Order food\n4. Show the bill\n5. Exit")
        choice = ask_number("Choose an option: ")
        if choice == 5:
            print("Goodbye.")
            return
        if choice == 1:
            booking = check_in(next_room)
            next_room += 1
        elif choice not in (2, 3, 4):
            print("Please choose a number from 1 to 5.")
        elif booking is None:
            print("Please enter the guest's details first (option 1).")
        else:
            try:
                if choice == 2:
                    choose_room(booking)
                elif choice == 3:
                    order_food(booking)
                else:
                    print("\n" + booking.bill())
            except ValueError as error:
                print(error)


if __name__ == "__main__":
    main()
