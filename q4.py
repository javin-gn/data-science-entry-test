def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    # Check if s is a string
    if not isinstance(s, str):
        return -1
    
    # Reverse the string
    return s[::-1]


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
if __name__ == "__main__":
    # - "Hello World"
    result = string_reverse("Hello World")
    #should print dlroW olleH
    print(result)

    # - "Python"
    result = string_reverse("Python")
    #should print nohtyP
    print(result)

    # test invalid string
    result = string_reverse(1)
    #should print -1
    print(result)

