total_seats = 20
seats = ["Empty"] * total_seats
passenger_data = {}
ticket_price = 5000

def display_seats():
    print("\nSeat Status")
    for i in range(total_seats):
        print("Seat", i+1, ":", seats[i])

def available_seats():
    count = 0
    for s in seats:
        if s == "Empty":
            count += 1
    print("Available seats:", count)

def book_seat():
    name = input("Enter passenger name: ")
    age = input("Enter passenger age: ")
    gender = input("Enter gender: ")
    seat_no = int(input("Enter seat number to book (1-20): "))

    if seat_no < 1 or seat_no > total_seats:
        print("Invalid seat number")
        return

    if seats[seat_no-1] != "Empty":
        print("Seat already booked")
        return

    seats[seat_no-1] = name

    passenger_data[name] = {
        "Age": age,
        "Gender": gender,
        "Seat": seat_no,
        "Price": ticket_price
    }

    print("\nBooking Successful")
    print("Passenger:", name)
    print("Seat Number:", seat_no)
    print("Ticket Price:", ticket_price)

def cancel_reservation():
    name = input("Enter passenger name to cancel reservation: ")

    if name not in passenger_data:
        print("Passenger record not found")
        return

    seat_no = passenger_data[name]["Seat"]
    seats[seat_no-1] = "Empty"
    del passenger_data[name]

    print("Reservation cancelled for", name)

def search_passenger():
    name = input("Enter passenger name to search: ")

    if name in passenger_data:
        data = passenger_data[name]
        print("\nPassenger Found")
        print("Name:", name)
        print("Age:", data["Age"])
        print("Gender:", data["Gender"])
        print("Seat:", data["Seat"])
        print("Ticket Price:", data["Price"])
    else:
        print("Passenger not found")

def show_reservations():
    if len(passenger_data) == 0:
        print("No reservations available")
        return

    print("\nPassenger Reservation List")
    for name, details in passenger_data.items():
        print("Name:", name)
        print("Age:", details["Age"])
        print("Gender:", details["Gender"])
        print("Seat:", details["Seat"])
        print("Ticket Price:", details["Price"])
        print("---------------------------")

def total_collection():
    total = 0
    for p in passenger_data.values():
        total += p["Price"]
    print("Total Ticket Collection:", total)

while True:
    print("\n===== Airline Reservation System =====")
    print("1. View Seats")
    print("2. Book Seat")
    print("3. Cancel Reservation")
    print("4. View Passenger List")
    print("5. Search Passenger")
    print("6. Available Seats")
    print("7. Total Ticket Collection")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_seats()

    elif choice == "2":
        book_seat()

    elif choice == "3":
        cancel_reservation()

    elif choice == "4":
        show_reservations()

    elif choice == "5":
        search_passenger()

    elif choice == "6":
        available_seats()

    elif choice == "7":
        total_collection()

    elif choice == "8":
        print("Exiting system")
        break

    else:
        print("Invalid option")
