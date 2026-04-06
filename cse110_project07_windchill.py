# Calculate windchill

# The equation is wind chill (F) = 35.74 + (0.6215 * T) - (35.75 * (V ** 0.16)) + (0.4275 * T * (V ** 0.16))
    # T is temperature in F, V is wind speed in mph.

wind_chill_F = 0

def predict_windchill_F(t= 1.0, v= 1.0):
    # Calculate windchill from temperature (t) in Fahrenheit and wind speed (v) in miles per hour.
    global wind_chill_F
    wind_chill_F = 35.74 + (0.6215 * t) - (35.75 * (v ** 0.16)) + (0.4275 * t * (v ** 0.16))
    return wind_chill_F

f = 0

def convert_F_to_C(c= 1.0):
    # Convert Celcius to Fahrenheit
    global f
    f = (c * (9 / 5)) + 32
    return f

temp = float(input("What is the temperature? "))

f_or_c = True

while f_or_c:
    kind = input("Fahrenheit or Celsius (F/C)? ")
    if kind.upper() not in ["F", "C"]:
        print("Not a valid temperature unit.")
    else:
        f_or_c = False


wind_speeds = list(range(5, 65, 5)) # second number = ending one is exclusive

if kind.upper() == "F":
    for w in wind_speeds:
        predict_windchill_F(t= temp, v= w)
        print(f"At temperature {temp} F, and wind speed {w} mph, the windchill is: {wind_chill_F:.2f} F")
elif kind.upper() == "C":
    for w in wind_speeds:
        convert_F_to_C(c= temp)
        predict_windchill_F(t= f, v= w)
        print(f"At temperature {f} F ({temp} C), and wind speed {w} mph, the windchill is: {wind_chill_F:.2f} F")
