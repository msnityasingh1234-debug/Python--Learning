color = {
    "x" : "0",
    "y" : "1",
    "speed" : "medium"
}
print(f"Original position {color['x']}")
if color["speed"] == "slow":
    x_0 = 1
elif color["speed"] == "medium":
    x_0 = 2
else:
    x_0 = 3

color["x"] = int(color["x"]) + x_0 
print(f"New poisition {color['x']}")