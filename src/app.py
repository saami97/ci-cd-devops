def discount(price, percentage):

    if not 0 <= percentage <= 100:
        raise SystemExit("Invalid Input: Discount percentage must be between 0 and 100.")
       
    return round(price * (1 - percentage / 100), 2)
    
    
    if price < 0:
        raise ValueError("Price must be non-negative.")
    return round(price * (1 - percentage / 100), 2)
if __name__ == "__main__":
        print(discount(100, 10))  # Expected output: 90.0   