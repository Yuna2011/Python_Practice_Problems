### Write a program that reads a binary number as a string (e.g. "101101") and calculates its decimal equivalent without using built-in conversion function. 

denary = 0

binary = input("Enter binary number: ")

number = list(binary)
number.reverse()



# Use enumerate to safely get the true index and the value together
for index, num in enumerate(number):
    # Calculate the positional power of 2
    multiplier = 2 ** index
    # Multiply by the bit (0 or 1) and add to total
    denary += int(num) * multiplier

print(index)