#
#"WORLD" -> (W-D) + (O-L) + R = 19 + 3 + 82 = 104
#"WIDE" -> (W-E) + (I-D) = 18 + 5 = 23
#"WEB" -> (W-B) + E = 20 + 69 = 90
#


def calculate_value(substring):
    value = 0
    # For pairs of characters in the substring (first-last, second-second last, etc.)
    length = len(substring)
    for i in range(length // 2):
        value += abs(ord(substring[i]) - ord(substring[length - i - 1]))
    
    # If there's a middle character, add its ASCII value (for odd-length substrings)
    if length % 2 == 1:
        value += ord(substring[length // 2])
    
    return str(value)

def process_input(input_string):
    # Split the input string by spaces to get individual substrings
    substrings = input_string.split()
    
    # Calculate the value for each substring and concatenate the results
    result = ''.join(calculate_value(substring) for substring in substrings)
    
    return result

# Example usage
input_string = "WORLD WIDE WEB"
output = process_input(input_string)
print("Output:", output)
