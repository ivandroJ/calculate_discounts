# check if value is float
def is_float(value):
    try:
        float(value)
        return True
    except ValueError:
        return False

#retieve only float, otherwise keep asking of a valid input
def input_float(message):
    value = input(message)
    while not is_float(value):
        print('Invalid input, only numbers!')
        value = input(message)
    return float(value)    

#calculate the discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price
    
    
# Prompt the user to enter the original price and ensure it's a float
price = input_float("Enter the original price: ")
# Prompt the user to enter the discount percentage and ensure it's a float
discount_percent = input_float("Enter the discount percentage: ")

# Calculate the final price after applying the discount (if applicable)
final_price = calculate_discount(price, discount_percent)

# Print the final price with discount if discount is 20% or more, otherwise print original price
if discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
else:
    print(f"No discount applied. Price remains: {final_price:.2f}")
