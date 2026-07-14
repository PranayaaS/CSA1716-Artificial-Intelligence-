def vacuum_cleaner():
    roomA = "Dirty"
    roomB = "Dirty"
    location = "A"

    while roomA == "Dirty" or roomB == "Dirty":

        if location == "A":
            if roomA == "Dirty":
                print("Cleaning Room A")
                roomA = "Clean"
            location = "B"

        elif location == "B":
            if roomB == "Dirty":
                print("Cleaning Room B")
                roomB = "Clean"
            location = "A"

    print("Both Rooms Clean")

vacuum_cleaner()