# a simple calculator thay performs additon
def get_numbers():
    numbers = []
    print("Enter numbers one by one")

    while True:
        user_input = input('Enter a number ').strip()
        if user_input.lower() == 'done':
            break
        try:
            number = float(user_input)
            numbers.append(number)
        except ValueError:
            print("Invalid input. Pleas input a valid number")

    return get_numbers

def main():
   '''
    Main function to run a calculator
    '''
   print("=" * 50)
   print("Welcome to collaborative calculator")
   print("=" * 50)

   numbers = get_numbers()

   if len(numbers) == 0:
       print("No numbers entered. Exiting!")
       return
   
print("f\n You entered: {numbers}")
print("\nWhat option would you like to perform?\n")
print("1 - Add")
print("2 - Multiply")
    
choice = input("Enter your choice 1 or 2: ").strip()

if choice == '1':
    print("Addition feature by Francis coming soon")

elif choice ==2:
    print("Multipication feature by Gift coming soon")

else:
    print("Invalid choice. Please select 1 or 2")

if __name__ == "__main__":
    main()

   
    