def calculate_discount(price,discount_percent):

    if discount_percent >= 20:
      final_price = price - (price * discount_percent / 100 )
      return final_price
    else:
      return price

try:

     original_price = float(input("Please enter the original price:"));
    
     discount_percentage =float(input("Please enter the discount percentage:"));

     final_price = calculate_discount(original_price, discount_percentage)

     if final_price < original_price:
        print(f"Final price after discount: {final_price:.2f}")
     else:
        print(f"No discount applied. Original price: {original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter a valid number.")
    