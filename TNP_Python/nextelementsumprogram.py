#
# 2 + 5 = 7 
# 5 + 1 = 6
# 1 + 7 = 8
# 7 + 9 = 16
# 9 + 3 = 12
#

def sum_next_elements(input_list):
    output_list = []
    
    # Loop through the list until the second to last element
    for i in range(len(input_list) - 1):
        # Append the sum of the current element and the next one
        output_list.append(input_list[i] + input_list[i + 1])
    
    # For the last element, since it doesn't have a next element, append it as is
    output_list.append(input_list[-1])
    
    return output_list

# Example usage
input_list = [2, 5, 1, 7, 9, 3]
output = sum_next_elements(input_list)
print("Output:", output)
