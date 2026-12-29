# Hotel booking and billing

A Python program that runs in the terminal and handles a guest's stay, from check-in to the final bill. I started it while learning Python in 2022.

## What it does

- Records the guest's name, address and dates, and gives them a room number
- Offers four room classes and works out the rent for the stay
- Takes food and drink orders
- Prints a bill with room rent, food, the service charge and the total
- Asks again when a date or number isn't valid

Bookings are kept only while the program is running.

## Example bill

```
**** TOTAL BILL ****
Name:            Test Guest
Address:         12 Example Street
Check-in:        2026-10-01
Check-out:       2026-10-04 (nights: 3)
Room number:     1
Room class:      Class B
Room rent:       9,000
Food:            220
Subtotal:        9,220
Service charge:  1,000
Grand total:     10,220
```

## Running it

You need Python 3.8 or later, with nothing else to install.

```
python main.py
```

To run the tests:

```
python -m unittest
```

## Author

Benjamin Musyoki: [GitHub](https://github.com/BEN-JAH) · [Portfolio](https://benjaminmusyoki-github-io.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/benjamin-musyoki-a597a2222/)
