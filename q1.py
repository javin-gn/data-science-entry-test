def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check if both x and y are numeric (int or float)
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1
    else: 
        
        print ("X value: ", y)
        print ("Y value: ", x)


# Task 2
# Invoke the function "swap" using the following scenarios:
if __name__ == "__main__":
    # - "Apple", 10
    print("Executing swap(\"Apple\", 10)")
    result = swap("Apple", 10)
    #should print -1
    if result == -1:
        print(result)

    # - 9, 17
    print("Executing swap(9, 17)")
    #should print X value:  17 Y value:  9
    swap(9, 17)

