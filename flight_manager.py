import os

def load_flights(filename="flights.txt"):
    flights = {}
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    flight_no, origin, destination, seats = parts
                    flights[flight_no] = {
                        "origin": origin,
                        "destination": destination,
                        "seats": int(seats)
                    }
    except FileNotFoundError:
        print(f"Error: {filename} not found!")
    return flights


def save_flights(flights, filename="flights.txt"):
    try:
        with open(filename, "w") as f:
            for flight_no, details in flights.items():
                f.write(f"{flight_no},{details['origin']},{details['destination']},{details['seats']}\n")
    except Exception as e:
        print(f"Error writing flights file: {e}")


def recursive_search(flights, destination, keys=None, results=None):
    if keys is None:
        keys = list(flights.keys())
        results = []

    if not keys:
        return results

    flight_no = keys[0]
    if flights[flight_no]["destination"].lower() == destination.lower():
        results.append(f"{flight_no} from {flights[flight_no]['origin']} to {destination}")

    return recursive_search(flights, destination, keys[1:], results)
