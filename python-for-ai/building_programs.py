

def check_weather(temp,name="henryyy"):
    if temp>25:
        print(f'its hot { temp}* {name}')
    else:
        print('its nice weather')

check_weather(26)


tax_rate=0.08 #global variable 

def calculate_total(price,  discount):

    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

# Order matters!
calculate_total(101, 10)  # $98


# returning the values

def calculate(a,b):
    return a*b+a

# Store the returned value
result = calculate(2,39)
print(result)


def calculate_area(width, height):
    area = width * height
    return area

# Store the returned value
room_area = calculate_area(10, 12)
print(f"Room size: {room_area} sq ft")  # Room size: 120 sq ft




def get_min_max(numbers):
    return min(numbers), max(numbers)

# Get both values
minimum, maximum = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9

# Or as a tuple
result = get_min_max([5, 2, 8, 1, 9])
print(result)  # (1, 9)