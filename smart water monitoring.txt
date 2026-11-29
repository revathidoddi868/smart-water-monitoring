print("SMART WATER MONITORING SYSTEM")

water_level = int(input("Enter water level (0-100): "))

print("Water Level:", water_level, "%")

if water_level >= 90:
    print("WARNING: Tank is FULL!")

elif water_level <= 20:
    print("ALERT: Water Level is LOW!")

else:
    print("Water Level is NORMAL.")
    