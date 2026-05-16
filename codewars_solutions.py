# Solution: Even or Odd
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


# Solution: Convert a Number to a String
def number_to_string(num):
    return str(num)


# Solution: Remove String Spaces
def no_space(x):
    return x.replace(" ", "")

# OR, if you chose Vowel Count
# def get_count(string):
#     return sum(1 for char in string if char in 'aeiouAEIOU')
#will return if I find this solution, problem done in different language


# Solution for Array.diff in python
def array_diff(a, b):
    # Use a set for 'b' to improve lookup speed from 0(n) to 0(1)
    # This makes the overall complexity 0(n) instead of 0(n*m)
    b_set = set(b) # had grammar error, pluralization must match initial definition
    return [item for item in a if item not in b_set]

# Remove First and Last Character solution
# Python:
def remove_char(s):
    #your code here
    return s[1:-1]

# Combining N Ratios Solution
import math
from functools import reduce

def ratio_combinator(ratios):
    # Parse ratios into list of tuples
    pairs = [list(map(int, r.split(':'))) for r in ratios]
    
    current_ratio = pairs[0]
    
    for i in range(1, len(pairs)):
        next_ratio = pairs[i]
        
        # Current combined: [a, b, c], Next: [x, y]
        # Match c and x by finding LCM
        common = math.lcm(current_ratio[-1], next_ratio[0])
        
        # Scale current and next to match at the 'common' point
        multiplier1 = common // current_ratio[-1]
        multiplier2 = common // next_ratio[0]
        
        # Combine
        current_ratio = [val * multiplier1 for val in current_ratio] + \
                        [next_ratio[1] * multiplier2]
        
    # Simplify the final ratio
    final_gcd = reduce(math.gcd, current_ratio)
    simplified = [str(val // final_gcd) for val in current_ratio]
    
    return ":".join(simplified)

# Example usage:
# ratio_combinator(["12:4","3:7","24:30"])
#  -> '36:12:28:35'

# Combining N Ratios Problem solution END

# Square every digit problem solution
def square_digits(num):
    # Your code here
    # Convert number to string to interate over each digit
    # Square each digit, convert back to string, and join them
    res = "".join(str(int(digit)**2) for digit in str(num))
    
    # Return the concatenated result as an integer
    return int(res)