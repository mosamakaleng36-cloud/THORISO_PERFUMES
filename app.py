Yellow = "\033[93m"
Red = "\033[91m"
Blue = "\033[94m"
Green = "\033[92m"
Purple = "\033[95m"
Cyan = "\033[96m"
Reset = "\033[0m"

temperature = input(f'{Blue}temperature: {Reset}')
temperature = int(temperature)
if temperature <= 5:
    print("Freezing point")
elif temperature < 25:
    print("Very cold")
elif temperature >= 25 and temperature < 35:
    print("Cool")
elif temperature == 35:
    print("Normal")
elif temperature > 35 and temperature < 45:
    print("Hot")
else:
    print("Very Hot")
