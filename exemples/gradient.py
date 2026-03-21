from pratik.color import HueGradient, Color, MultipleGradient

# =-= =-= =-= =< How Init Color >= =-= =-= =-= #

gradient = HueGradient()
print("gradient = HueGradient() | gradient:", gradient)
gradient = HueGradient(initial_color=Color(1.0, 1.0, 0.0))
print("gradient = HueGradient(initial_color=Color(1.0, 1.0, 0.0)) | gradient:", gradient)

# =-= =-= =-= =< Concatenating the Color >= =-= =-= =-= #

print("(str):", str(HueGradient(Color(1.0, 0.5, 0))))
print("(int):", int(HueGradient.by_hexadecimal("#00FF00")))

# =-= =-= =-= =< Color Properties >= =-= =-= =-= #

gray = HueGradient(Color(0.5, 0.5, 0.5))
dark_gray = HueGradient(Color(0.1, 0.1, 0.1))  # dark gray
red = HueGradient(Color(1.0, 0.0, 0.0))  # red
green = HueGradient(Color(0.0, 1.0, 0.0))  # green
blue = HueGradient(Color(0.0, 0.0, 1.0))  # blue
orange = HueGradient(Color(1.0, 0.5, 0.0))
white = HueGradient(Color(1.0, 1.0, 1.0))  # white
color = HueGradient(Color(0.8, 0.5, 0.4))  # warm
color2 = MultipleGradient(red, orange, blue)

print("Gradient #1:")
s = 0
for step in color.iter(20):
    print("\t{}) {}".format(s, step))
    s += 1

print("Gradient #2:")
s = 0
for step in color2.iter(20):
    print("\t{}) {}".format(s, step))
    s += 1

print("Color is warm:", color)
print("Red in 255 scale:", color.red255)
print("Hexadecimal:", color.hexadecimal)
print("Max:", color.max)  # (Red is strongest)
print("Min:", color.min)  # (Blue is weakest)

print("Grey range:", gray.range)  # no color, just gray

print("Warm range:", color.range)  # 0.8 - 0.4 = 0.4 → moderately vivid

print("Orange range:", orange.range)  # 1.0 - 0.0 = 1.0 → vivid

print("The biggest value:", color.value)
print("The lightness", color.lightness)  # (0.8 + 0.4)/2 = 0.6 → medium lightness

print("Dark grey lightness", dark_gray.lightness)  # 0.1 → dark

print("Red hue", color.hue)

print("Green hue", color.hue)

print("Vlue hue", color.hue)

print("Red saturation:", red.saturation_value)  # full color
print("Color saturation:", color.saturation_value)
print("White saturation:", white.saturation_value)  # no color

print("Color saturation lightness:", color.saturation_lightness)  # quite saturated
print("Grey saturation lightness:", gray.saturation_lightness)

print("Color HSL:", tuple(round(v, 10) for v in color.hsl))
print("Red HSL:", red.hsl)