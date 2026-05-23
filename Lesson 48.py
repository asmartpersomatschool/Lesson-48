#Check if the given number is an Armstrong number or not.
def is_armstrong_number(num):
    digits_str = str(num)
    num_digits = len(digits_str)
    armstrong_sum = sum(int(digit) ** num_digits for digit in digits_str)
    return armstrong_sum == num
number = 153
print(f"Is {number} Armstrong? {is_armstrong_number(number)}")
#Calculate all factors of a given number
def get_factors(n):
    factors = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            factors.append(i)
            if i != n // i:
                factors.append(n // i)
    return sorted(factors)
number = 28 
print(f"Factors of {number}: {get_factors(number)}")
#Take the roman numeral from the user and change it to an integer
def roman_to_int(s: str) -> int:
    roman_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    prev_value = 0

    for char in reversed(s):
        value = roman_map[char]
        if value < prev_value:
            total -= value
        else:
            total += value
        prev_value = value
    return total
roman = "MCMXCVI"
print(f"The integer value of {roman} is {roman_to_int(roman)}.")