import os

def book_ticket(flights, flight_no, passenger_name, booking_file="bookings.txt"):
    if flight_no not in flights:
        print("Invalid Flight Number!")
        return False
    if flights[flight_no]["seats"] <= 0:
        print("No seats available for this flight!")
        return False

    flights[flight_no]["seats"] -= 1
    with open(booking_file, "a") as f:
        f.write(f"{passenger_name},{flight_no}\n")
    print(f"Booking successful for {passenger_name} on flight {flight_no}")
    return True


def cancel_ticket(flights, flight_no, passenger_name, cancel_file="cancellations.txt", booking_file="bookings.txt"):
    if flight_no not in flights:
        print("Invalid Flight Number!")
        return False

    if not os.path.exists(booking_file):
        print("No bookings found!")
        return False

    with open(booking_file, "r") as f:
        bookings = f.readlines()

    updated_bookings = []
    found = False
    for line in bookings:
        name, booked_flight = line.strip().split(",")
        if name == passenger_name and booked_flight == flight_no and not found:
            found = True
            continue
        updated_bookings.append(line)

    if not found:
        print("Booking not found!")
        return False

    with open(booking_file, "w") as f:
        f.writelines(updated_bookings)

    with open(cancel_file, "a") as f:
        f.write(f"{passenger_name},{flight_no}\n")

    flights[flight_no]["seats"] += 1
    print(f"Ticket for {passenger_name} on flight {flight_no} cancelled.")
    return True
