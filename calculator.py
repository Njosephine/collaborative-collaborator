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

    return numbers

def mutiply_numbers(numbers):
    '''
    Multiply all numbers in a list
    '''
    result = 1
    for number in numbers:
     
       result *= number  # result = result * number
    
    return result

def add_numbers(numbers):
    '''
    Add all numbers in a list
    '''
    return sum(numbers)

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
   
   print(f"\n You entered: {numbers}")
   print("\nWhat option would you like to perform?\n")
   print("1 - Add")
   print("2 - Multiply")
    
   choice = input("Enter your choice 1 or 2: ").strip()

   if choice == '1':
    result = add_numbers(numbers)
    print(f"\n Result: {'+'.join(map(str, numbers))}= {result}")

   elif choice =='2':
    result = mutiply_numbers(numbers)
    print(f"\n Result: {' x '.join(map(str, numbers))} = {result}")

   else:
    print("Invalid choice. Please select 1 or 2")

if __name__ == "__main__":
    main()

   
    