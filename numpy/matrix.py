# Read the number of rows and columns
M = int(input("Enter the number of rows: "))
N = int(input("Enter the number of columns: "))

# Initialize an empty list to store the matrix
parking_lot = []

# Read the matrix input from the user
print("Enter the matrix row by row:")
for _ in range(M):
    row = list(map(int, input().split()))
    parking_lot.append(row)

# Function to find the row with the maximum number of cars
def find_row_with_max_cars(matrix):
    max_cars = -1
    row_index = -1
    for i, row in enumerate(matrix):
        cars_count = sum(row)
        if cars_count > max_cars:
            max_cars = cars_count
            row_index = i
    return row_index + 1  # Adding 1 to match the actual row number

# Find and print the row with the maximum number of cars
max_cars_row = find_row_with_max_cars(parking_lot)
print(f"{max_cars_row} Row {max_cars_row} has maximum number of 1.")
