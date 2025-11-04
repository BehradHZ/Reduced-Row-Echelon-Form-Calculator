from fractions import Fraction

def print_matrix(matrix, columns):
    """
    Prints the matrix data, skipping the pivot-tracking column 0.
    """
    for row in matrix:
        # print(*row) # Uncomment to see the pivot column (index 0)
        print(*[str(val) for val in row[1:]])


def sort_working_matrix(matrix):
    """
    Sorts the matrix in-place based on pivot position (column 0).
    Rows with pivot 0 (zero rows) are moved to the bottom.
    """

    def sort_key(row):
        pivot_col = row[0]
        if pivot_col == 0:
            return float('inf')  # Put zero rows at the end
        return pivot_col

    matrix.sort(key=sort_key)


def row_scaling(row, c):
    """
    Scales a row by constant c, skipping pivot column 0.
    """
    for i in range(1, len(row)):
        row[i] *= c


def row_replacement(constant_row, changing_row, c, columns):
    """
    Performs changing_row = changing_row + c * constant_row.
    It then RE-CALCULATES the pivot position for changing_row.
    """

    for i in range(1, columns + 1): # Perform row operation on data columns
        changing_row[i] += c * constant_row[i]

    changing_row[0] = 0  # Reset
    for col in range(1, columns + 1):
        if changing_row[col] != Fraction(0):
            changing_row[0] = col
            break


def get_new_matrix():
    """
    Asks user for dimensions and matrix data, returns it with pivot column.
    """
    while True:
        try:
            rows, columns = map(int, input("Enter rows and columns:\n").split())
            if rows > 0 and columns > 0:
                break
            else:
                print("Rows and columns must be positive.")
        except ValueError:
            print("Invalid input! Please enter a valid number.\n")

    input_matrix = []
    print(f"Enter your {rows}x{columns} matrix, one row at a time:")

    for i in range(rows):
        while True:
            try:
                row_string = input()
                row = [Fraction(num) for num in row_string.split()]

                if len(row) != columns:
                    print(f"Invalid input! Please enter exactly {columns} numbers.\n")
                else:
                    # makes the first column free to save pivot positions
                    input_matrix.append([0] + row)
                    break
            except ValueError:
                print("Invalid input! Please only enter valid numbers.\n")

    working_matrix = [row.copy() for row in input_matrix]

    # Find initial pivots
    for r in range(rows):
        for col in range(1, columns + 1):
            if working_matrix[r][col] != Fraction(0):
                working_matrix[r][0] = col
                break

    return working_matrix, rows, columns


def perform_auto_reduction(working_matrix, rows, columns):
    """
    Takes a matrix and calculates/prints its Echelon and RREF.
    """
    # 1. Echelon Form
    sort_working_matrix(working_matrix)
    for i in range(rows):
        pivot_column = working_matrix[i][0]
        if pivot_column == 0:
            continue

        pivot_value = working_matrix[i][pivot_column]

        for j in range(i + 1, rows):
            value_to_eliminate = working_matrix[j][pivot_column]

            if value_to_eliminate == Fraction(0):
                continue

            c = -Fraction(value_to_eliminate, pivot_value)
            row_replacement(working_matrix[i], working_matrix[j], c, columns)

        sub_matrix = working_matrix[i + 1:]
        sort_working_matrix(sub_matrix)
        for r in range(len(sub_matrix)):
            working_matrix[i + 1 + r] = sub_matrix[r]

    print("\nEchelon Form:")
    print_matrix(working_matrix, columns)
    print("-----------")

    # 2. Reduced Echelon Form
    for i in range(rows - 1, -1, -1):
        pivot_column = working_matrix[i][0]
        if pivot_column == 0:
            continue  # Skip zero rows

        pivot_value = working_matrix[i][pivot_column]

        # Scale pivot to 1
        if pivot_value != 1:
            scaling_factor = Fraction(1, pivot_value)
            row_scaling(working_matrix[i], scaling_factor)

        # Eliminate values above the pivot
        for j in range(i - 1, -1, -1):
            value_to_eliminate = working_matrix[j][pivot_column]

            if value_to_eliminate == Fraction(0):
                continue

            c = -value_to_eliminate
            row_replacement(working_matrix[i], working_matrix[j], c, columns)

    print("Reduced Echelon Form:")
    print_matrix(working_matrix, columns)
    print("-----------")

print("Welcome to row reduction application!\n"
      "How can I help you?\n"
      "1. Automatic Echelon and Reduced Echelon calculator\n"
      "2. Manual operations")

while True:
    try:
        choice = int(input())
        if choice in [1, 2]:
            break
        else:
            print("Please enter 1 or 2.")
    except ValueError:
        print("Please enter 1 or 2.")

# Automatic
if choice == 1:
    working_matrix, rows, columns = get_new_matrix()
    perform_auto_reduction(working_matrix, rows, columns)

elif choice == 2:
    working_matrix, rows, columns = get_new_matrix()

    print("\nInitial Matrix:")
    print_matrix(working_matrix, columns)
    print("-----------")
    print("Enter operations (e.g., 'r1 <> r2', 'r1 *= 2/3', 'r1 += -2r2')")
    print("Type 'auto' to finish automatically, or 'exit' to quit.")
    print("-----------")

    while True:
        op = input().strip()  # Get user command

        if op.lower() == 'exit':
            print("Exiting manual mode.")
            break

        elif op.lower() == 'auto':
            print("\nSwitching to Automatic Mode...")
            print("Calculating Echelon and RREF from current matrix:")
            perform_auto_reduction(working_matrix, rows, columns)
            print("Exiting application.")
            break  # Exit manual loop

        try:
            # Operation Swap (r1<>r2)
            if '<>' in op:
                parts = op.split('<>')
                if len(parts) != 2: raise ValueError("Swap format is 'rA <> rB'")
                r1_idx = int(parts[0][1:]) - 1
                r2_idx = int(parts[1][1:]) - 1
                if not (0 <= r1_idx < rows and 0 <= r2_idx < rows):
                    raise IndexError(f"Row index out of bounds. Must be 1-{rows}.")

                working_matrix[r1_idx], working_matrix[r2_idx] = working_matrix[r2_idx], working_matrix[r1_idx]
                print(f"Swapped R{r1_idx + 1} and R{r2_idx + 1}")

            # Operation Scaling (r1 *= 3/2)
            elif '*=' in op:
                parts = op.split('*=')
                if len(parts) != 2: raise ValueError("Scaling format is 'rA *= c'")
                r_idx = int(parts[0][1:]) - 1
                c = Fraction(parts[1])
                if not (0 <= r_idx < rows):
                    raise IndexError(f"Row index out of bounds. Must be 1-{rows}.")

                row_scaling(working_matrix[r_idx], c)

                # Manually update pivot after scaling
                changed_row = working_matrix[r_idx]
                changed_row[0] = 0  # Reset
                for col in range(1, columns + 1):
                    if changed_row[col] != Fraction(0):
                        changed_row[0] = col
                        break
                print(f"Scaled R{r_idx + 1} by {c}")

            # Operation Replacement (r1 += -3/2r2)
            elif '+=' in op:
                parts = op.split('+=')
                if len(parts) != 2: raise ValueError("Replacement format is 'rA += c*rB'")
                r_target_idx = int(parts[0][1:]) - 1
                op_part = parts[1].replace(" ", "")  # Remove spaces

                r_split_idx = op_part.rfind('r')
                if r_split_idx == -1:
                    raise ValueError("Invalid replacement format. Missing 'r' for source row.")

                c_str = op_part[:r_split_idx]
                r_source_idx_str = op_part[r_split_idx + 1:]
                r_source_idx = int(r_source_idx_str) - 1

                if c_str == "":
                    c = Fraction(1)
                elif c_str == "-":
                    c = Fraction(-1)
                else:
                    c = Fraction(c_str)

                if not (0 <= r_target_idx < rows and 0 <= r_source_idx < rows):
                    raise IndexError(f"Row index out of bounds. Must be 1-{rows}.")

                row_replacement(working_matrix[r_source_idx], working_matrix[r_target_idx], c, columns)
                print(f"Performed R{r_target_idx + 1} = R{r_target_idx + 1} + ({c})*R{r_source_idx + 1}")

            else:
                print("Invalid operation syntax. Try again.")
                continue

        except (ValueError, IndexError, ZeroDivisionError) as e:
            print(f"Invalid input. Please check syntax/rows. Error: {e}")
            continue

        print("\nCurrent Matrix:")
        print_matrix(working_matrix, columns)
        print("-----------")