import numpy as np


matrixA = None
matrixB = None



def input_matrix(name):
    while True:
        try:
            print(f"\nEnter details for Matrix {name}")

            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))

            matrix = []

            print(f"\nEnter values for Matrix {name}")

            for i in range(rows):
                while True:
                    row = list(map(int, input(f"Enter row {i+1}: ").split()))

                    if len(row) != cols:
                        print(f"Please enter exactly {cols} values.")
                    else:
                        break

                matrix.append(row)

            return np.array(matrix)

        except ValueError:
            print("\nInvalid input! Please enter only numbers.")



def add_matrices():
    global matrixA, matrixB

    if matrixA is None or matrixB is None:
        print("\nPlease enter Matrix A and Matrix B first.")
        return

    if matrixA.shape == matrixB.shape:
        print("\nAddition Result:\n")
        print(matrixA + matrixB)
    else:
        print("\nMatrices must have the same dimensions.")



def subtract_matrices():
    global matrixA, matrixB

    if matrixA is None or matrixB is None:
        print("\nPlease enter Matrix A and Matrix B first.")
        return

    if matrixA.shape == matrixB.shape:
        print("\nSubtraction Result:\n")
        print(matrixA - matrixB)
    else:
        print("\nMatrices must have the same dimensions.")



def multiply_matrices():
    global matrixA, matrixB

    if matrixA is None or matrixB is None:
        print("\nPlease enter Matrix A and Matrix B first.")
        return

    if matrixA.shape[1] == matrixB.shape[0]:
        print("\nMultiplication Result:\n")
        print(np.dot(matrixA, matrixB))
    else:
        print("\nMatrix multiplication is not possible.")



def transpose_matrix():
    global matrixA

    if matrixA is None:
        print("\nPlease enter Matrix A first.")
        return

    print("\nTranspose of Matrix A:\n")
    print(matrixA.T)



def determinant_matrix():
    global matrixA

    if matrixA is None:
        print("\nPlease enter Matrix A first.")
        return

    if matrixA.shape[0] == matrixA.shape[1]:
        print("\nDeterminant:\n")
        print(np.linalg.det(matrixA))
    else:
        print("\nDeterminant can only be calculated for square matrices.")



while True:

    print("\n===================================")
    print("      Matrix Operations Tool")
    print("===================================")
    print("1. Enter Matrix A and Matrix B")
    print("2. Matrix Addition")
    print("3. Matrix Subtraction")
    print("4. Matrix Multiplication")
    print("5. Matrix Transpose")
    print("6. Matrix Determinant")
    print("7. Display Matrices")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        matrixA = input_matrix("A")
        matrixB = input_matrix("B")

        print("\nMatrices saved successfully!")

    elif choice == "2":
        add_matrices()

    elif choice == "3":
        subtract_matrices()

    elif choice == "4":
        multiply_matrices()

    elif choice == "5":
        transpose_matrix()

    elif choice == "6":
        determinant_matrix()

    elif choice == "7":

        if matrixA is None:
            print("\nNo matrices have been entered.")
        else:
            print("\nMatrix A:")
            print(matrixA)

            print("\nMatrix B:")
            print(matrixB)

    elif choice == "8":
        print("\nThank you for using Matrix Operations Tool.")
        break

    else:
        print("\nInvalid choice. Please try again.")