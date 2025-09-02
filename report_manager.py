import os

def generate_report(booking_file="bookings.txt", cancel_file="cancellations.txt", report_file="report.txt"):
    bookings = []
    cancellations = []

    if os.path.exists(booking_file):
        with open(booking_file, "r") as f:
            bookings = f.readlines()

    if os.path.exists(cancel_file):
        with open(cancel_file, "r") as f:
            cancellations = f.readlines()

    with open(report_file, "w") as f:
        f.write("=== Daily Report ===\n\n")
        f.write("Bookings:\n")
        f.writelines(bookings if bookings else ["No bookings today.\n"])

        f.write("\nCancellations:\n")
        f.writelines(cancellations if cancellations else ["No cancellations today.\n"])

    print("Report generated successfully!")
