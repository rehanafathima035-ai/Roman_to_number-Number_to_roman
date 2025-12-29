def roman_to_int(s):
    roman_dict = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total =0
    prev_value =0

    for char in reversed(s):
        value = roman_dict[char]
        if value<prev_value:
            total -= value
        else:
            total+=value
        prev_value = value

    return total
def int_to_roman(num):
    value_map =[
        (1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),
        (100,'C'),(90,'XC'),(50,'L'),(40,'XL'),
        (10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')
    ]
    roman =""
    for value, symbol in value_map:
        while num >= value:
            roman += symbol
            num -=value
    return roman
number1 = int(input("Enter a number: "))
roman1 = int_to_roman(number1)
print(roman1)
print(roman_to_int(roman1))
roman2 = input("Enter a roman numeral: ")
number2 = roman_to_int(roman2)
print(number2)
print(int_to_roman(number2))