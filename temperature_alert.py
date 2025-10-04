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