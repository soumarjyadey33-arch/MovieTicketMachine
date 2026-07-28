available_seats = ["1A","3A","4B","6B","8C","4C"]


while True:
    opt = input(
        "Do you want to book a ticket, check available seats, or cancel a ticket? "
    ).lower()

    if opt == "book a ticket":
        seatopt = input(
            "Which row do you want your seat to be in (front/middle/back)? "
        ).lower()

        if seatopt == "front":
            print("Your seat is booked and its number is 3A")
            available_seats.remove("3A")
        elif seatopt == "middle":
            print("Your seat is booked and its number is 4B")
            available_seats.remove("4B")
        elif seatopt == "back":
            print("Your seat is booked and its number is 8C")
            available_seats.remove("8C")

    elif opt == "cancel a ticket":
        cancel = input("What was your seat number? ")
        print(f"Your seat {cancel} will be canceled.")
        available_seats.append(cancel)

    elif opt == "check available seats":
        print(f"Available seats: {available_seats}")



    opt2 = input("Do you want to continue? (yes/no): ").lower()

    if opt2 == "yes":
        continue
    elif opt2 == "no":
        break

        