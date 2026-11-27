null_dict1={
    "NAME":"MANAV",
    "CLASS":"100",
    "SUBJECT":{
        "HINDI":97,
        "MATHS":99,
    }
}
print(null_dict1)
print(null_dict1["SUBJECT"]["MATHS"])
print(null_dict1.keys())
print(list(null_dict1.keys()))
print(len(null_dict1))
print(null_dict1.values())
print(null_dict1.items())
print(null_dict1.get("NAME"))

print("======================================================================================")

color = {
    "devil" : "red",
}
print(color)
del color["devil"]
print(color)

print("======================================================================================")