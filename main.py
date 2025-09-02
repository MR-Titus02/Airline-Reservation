from flight_manager import load_flights, save_flights, recursive_search
from booking_manager import book_ticket, cancel_ticket
from report_manager import generate_report

def main():
    flights = load_flights()

    while True:
        print("\n--- Airline Reservation System ---")
        print("1. Book Ticket")
        print("2. Cancel Ticket")
        print("3. Search Flights (by Destination)")
        print("4. Generate Report")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            flight_no = input("Enter Flight Number: ")
            passenger = input("Enter Passenger Name: ")
            if book_ticket(flights, flight_no, passenger):
                save_flights(flights)

        elif choice == "2":
            flight_no = input("Enter Flight Number: ")
            passenger = input("Enter Passenger Name: ")
            if cancel_ticket(flights, flight_no, passenger):
                save_flights(flights)

        elif choice == "3":
            destination = input("Enter Destination: ")
            results = recursive_search(flights, destination)
            if results:
                print("\nAvailable Flights:")
                for r in results:
                    print(r)
            else:
                print("No flights found.")

        elif choice == "4":
            generate_report()

        elif choice == "5":
            print("Exiting system... Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
