def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    # Check if dct is a dictionary
    if not isinstance(dct, dict):
        return -1
    
    # If key exists, print original value
    if key in dct:
        print("Original value:", dct[key])
    
    # Update or add the key-value pair
    dct[key] = value
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
if __name__ == "__main__":
    # - {}, "name", "Alice"
    result = update_dictionary({}, "name", "Alice")
    #should print  {'name': 'Alice'}
    print("Updated dictionary:", result)

    # - {"age": 25}, "age", 26
    result = update_dictionary({"age": 25}, "age", 26)
    #should print {"age": 26}
    print("Updated dictionary:", result)

    # test dct is not a dictionary
    result = update_dictionary("dict", "age", 26)
    #should print -1
    print("Updated dictionary:", result)

