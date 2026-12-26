def discount(price, percentage):

    if not 0 <= percentage <= 100:
        raise SystemExit("Invalid Input: Discount percentage must be between 0 and 100.")
       
    return round(price * (1 - percentage / 100), 2)

     # Exit the program with an error code   
if __name__ == "__main__":
        print(discount(100, 10))  # Expected output: 90.0   
if __name__ == "__main__":
        print(discount(100, 10))  # Expected output: 90.0   