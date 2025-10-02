# def add_numbers(number1, number2):
#     total = number1 + number2
#     return total

# # Using the function
# result = add_numbers(5, 3)
# print("The sum is:", result)

def main(Principal_Amount, Rate_of_Interest, Time):
    return calculated_interest
    
Principal_Amount = int(input("enter your total amount: "))
Rate_of_Interest = int(input("enter your interest amount: "))
Time = int(input("enter a your investment in years: "))

calculated_interest = (Principal_Amount * Rate_of_Interest * Time) / 100

print(f"The simple interest for ${Principal_Amount:,.2f} at {Rate_of_Interest}% over {Time} years is ${calculated_interest:,.2f}.")
