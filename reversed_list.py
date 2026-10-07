def reversed_list(input_list):
    """
    This function takes a list as input and returns a new list that is the reverse of the input list.
    
    Parameters:
    input_list (list): The list to be reversed.
    
    Returns:
    list: A new list that is the reverse of the input list.
    """
    return input_list[::-1]
    #return input_list.reverse()  # This would reverse the list in place, but we want to return a new list instead.
    #return list(reversed(input_list))  # This is another way to reverse the list and return a new list.
    #return [input_list[i] for i in range(len(input_list)-1, -1, -1)]  # This is a manual way to reverse the list using a list comprehension.
    #for i in range(len(input_list)):
    #    return input_list[len(input_list)-1-i]  # This is another manual way to reverse the list using a for loop. -1 starts from the last index of the list
    #and the -i allows us to iterate backwards through the list.