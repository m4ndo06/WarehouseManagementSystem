def matrix_operations(matrix):
    total = matrix[0]
    for i in range(1, len(matrix)):
        operator = matrix[i][0]
        number = matrix[i][1]

        if operator == "+":
            total += number
        
        elif operator == "-":
            total -= number

        elif operator == "*": 
            total *= number

        elif operator == "/":
            total /= number
    
    return total
print(matrix_operations([10, ['+', 5], ['*', 2], ['-', 6]]))
print(matrix_operations([20, ['/', 2], ['-', 3]]))
print(matrix_operations([1, ['+', 1], ['+', 1], ['+', 1], ['+', 1], ['*', 5]]))
print(matrix_operations([10, ['/', 0]]))

    
                