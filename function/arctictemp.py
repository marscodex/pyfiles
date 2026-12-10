arctic_temperature = [10, 20, 30, 40, 50]
arctic_temperature_average = (sum(arctic_temperature) / len(arctic_temperature))
print("Average Arctic Temperature: ", round(arctic_temperature_average, 1), "°C")

highest_temperature = max(arctic_temperature)
print("Highest Arctic Temperature: ", highest_temperature, "°C")

minimum_temperature = min(arctic_temperature)
print("Minimum Arctic Temperature: ", minimum_temperature, "°C")