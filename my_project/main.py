# main.py

import geometry_calculations
import data_analysis_tools

radius = 5
area = geometry_calculations.calculate_area_circle(radius)
circumference = geometry_calculations.calculate_circumference_circle(radius)

print(f'Area of a circle with radius {radius}:{area}')
print(f'Circumference of a circle with radius {radius}:{circumference}')

rect = geometry_calculations.Rectangle(4, 6)
rect_area = rect.calculate_area()
rect_perimeter = rect.calculate_perimeter()

print(f"Area of rectangle: {rect_area}")
print(f"Perimeter of rectangle: {rect_perimeter}")

my_data = [2, 4, 5, 8, 1, 9]
mean_value = data_analysis_tools.calculate_mean(my_data)
print(f"Mean: {mean_value}")