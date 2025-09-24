def even_or_odd(number):
    
 #this is to fine the even or odd
    return "even" if number % 2 == 0 else "odd"


def positive_or_negative(number):
    #this is to find if the number is positive or negative
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"
 

def square(number):
   #this is to find the square of the number
    return number ** 2


def cube(number):
    #this is to find the cube of the number
    return number ** 3


def main():
  #this is where you call all the funtions to work
    number = int(input("Enter a number: "))
    
    parity = even_or_odd(number)
    sign = positive_or_negative(number)
    num_square = square(number)
    num_cube = cube(number)

    print("\n-- Results --")
    print(f"Number: {number}")
    print(f"Even/Odd: {parity}")
    print(f"Positive/Negative/Zero: {sign}")
    print(f"Square: {num_square}")
    print(f"Cube: {num_cube}")


if __name__ == "__main__":
    main()
