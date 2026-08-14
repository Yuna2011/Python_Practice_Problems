### Write a program that reads three test scores as input, calculates the average, and prints "Pass" if the average is 50 or above, otherwise "Fail". Print the average as well.

num_1 = int(input("First test score: "))
num_2 = int(input("Second test score: "))
num_3 = int(input("Third test score: "))

average = (num_1 + num_2 + num_3)/3

if average >= 50:
    print("Pass")
else:
    print("Fail")

print(average)