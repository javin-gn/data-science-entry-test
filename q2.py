def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    # Check if lst is a list
    if not isinstance(lst, list):
        return -1
    
    # Replace all occurrences
    print("Replacing ", find_val, "with", replace_val, "in", lst) 
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val

    return lst


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
if __name__ == "__main__":
    # - [1, 2, 3, 4, 2, 2], 2, 5
    lst = find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)
    #should print the lst as [1, 5, 3, 4, 5, 5]
    print (lst)

    # - ["apple", "banana", "apple"], "apple", "orange"
    lst = find_and_replace(["apple", "banana", "apple"], "apple", "orange")
    #should print  the lst as ['orange', 'banana', 'orange']
    print (lst)

    #test lst must be a list.
    lst = find_and_replace("list", 2, 5)
     #should print  -1
    print (lst)

