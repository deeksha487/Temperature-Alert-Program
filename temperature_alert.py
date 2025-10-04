# temperature_alert.py

def check_temperature_status(celsius):
    if celsius < 20:
        return "Cold"
    elif 20 <= celsius <= 30:
        return "Normal"
    else:
        return "Hot"

# Example usage
temperature_c = 35
status = check_temperature_status(temperature_c)

print(f"Temperature: {temperature_c}°C")
print(f"Status: {status}")
# temperature_alert.py

def check_temperature_status(celsius):
    if celsius < 20:
        return "Cold"
    elif 20 <= celsius <= 30:
        return "Normal"
    else:
        return "Hot"

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# Example usage
temperature_c = 35
status = check_temperature_status(temperature_c)
temperature_f = celsius_to_fahrenheit(temperature_c)

print(f"Temperature: {temperature_c}°C")
print(f"Status: {status}")
print(f"Temperature in Fahrenheit: {temperature_f}°F")