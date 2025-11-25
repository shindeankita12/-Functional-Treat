print("Welcome to the Data Analyzer and Transformer Program")
data = []
print("\nMain Menu:")
print("1. Input Data")
print("2. Display Data Summary (Built-in Functions)")
print("3. Calculate Factorial (Recursion)")
print("4. Filter Data by Threshold (Lambda Function)")
print("5. Sort Data")
print("6. Display Dataset Statistics (Return Multiple Values)")
print("7. Exit Program")

choice = input("Please enter your choice: ")

if choice == '1':
    try:
        raw = input("Enter data for a 1D array (separated by spaces): ")
        data = list(map(int, raw.strip().split()))
        print("Data has been stored successfully!")
    except ValueError:
        print("Invalid input! Please enter only numbers separated by spaces.")
        
data = [12, 20, 30, 45, 67, 70, 90]
total_elements = len(data)
minimum_value = min(data)
maximum_value = max(data)
sum_of_values = sum(data)
if total_elements > 0:
    average_value = sum_of_values / total_elements
else:
    average_value = 0 

print("Data Summary:")
print(f"- Total elements: {total_elements}")
print(f"- Minimum value: {minimum_value}")
print(f"- Maximum value: {maximum_value}")
print(f"- Sum of all values: {sum_of_values}")
print(f"- Average value: {average_value:.2f}")
num = int(input("Enter a number to calculate its factorial: "))
factorial = 1
if num < 0:
    print("Factorial does not exist for negative numbers.")
elif num == 0:
    print("Factorial of 0 is: 1")
else:
    for i in range(1, num + 1):
        factorial = factorial * i
    print(f"Factorial of {num} is: {factorial}")
data = [45, 56, 32, 78, 12, 90]
threshold = int(input("Enter a threshold value to filter out data above this value: "))
filtered_data = [x for x in data if x >= threshold]
print(f"Filtered Data (values >= {threshold}): {', '.join(map(str, filtered_data))}")

data = [34, 12, 56, 78, 43, 21, 90]
if data:
    order = input("Choose sorting option:\n1. Ascending\n2. Descending\nEnter your choice: ")
    if order == '1':
        sorted_data = sorted(data)
        print("Sorted Data in Ascending Order:", ", ".join(map(str, sorted_data)))
    elif order == '2':
        sorted_data = sorted(data, reverse=True)
        print("Sorted Data in Descending Order:", ", ".join(map(str, sorted_data)))
    else:
        print("Invalid sorting choice.")
else:
    print("No data available.")
if data:
    minimum = min(data)
    maximum = max(data)
    total = sum(data)
    average = total / len(data)
    
    print("Dataset Statistics:")
    print("Minimum value:", minimum)
    print("Maximum value:", maximum)
    print("Sum of all values:", total)
    print("Average value:\n{:.2f}".format(average))
else:
    print("No data available. Please input data first.")
choice = input("Please enter your choice: ")
print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
















































