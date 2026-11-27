car = {
    "MANAV ": "PAGANI",
    "ELON_MUSK" : "ROLLEYCS",
    "JOB_BAJUS" : "APPLE"
}
for rl,op in car.items():
    print(f"\nkey : {rl}")
    print(f"value : {op}")

print("======================================================================================")

language = {
    "INDIA" : "HINDI",
    "USA"  : "ENGLISH",
    "JAPAN" : "JAPENESE",
    "CHINA" : "CHINESE"
}
for cou,lan in language.items():
    print(f"{cou} uses {lan}")

print("======================================================================================")

name = {
    "manav" : "rich",
    "god" : "buddha"
}
for el in name.keys():
    print(el.title())

print("======================================================================================")

name = {

}
if "ie" not in name:
    print("SORRY")

print("======================================================================================")

language = {
    "math" : "manav",
    "richest_man" : "manav",
    "sigma" : "manav"
}
for name in sorted(language.keys()):
    print(f"{name.title()} thanks for say.")

print("======================================================================================")

language = {
    "math" : "manav",
    "richest_man" : "manav",
    "sigma" : "manav"
}
for na in sorted(language.values()):
    print(f"{na.title()} is a OG man.")

print("======================================================================================")

li_1 = {"color" : "black"}
li_2 = {"color" : "red"}
li_3 = {"color " : "green"}

li = [li_1,li_2,li_3]
for el in li:
    print(el)

print("======================================================================================")

alien = []
for rl in range(30):
    new = {
        "math" : "manav",
        "richest_man" : "manav",
        "sigma" : "manav"
    }
    alien.append(new)
for aliens in alien[:5]:
    print(aliens)
print(f"HI TH LENGHT OF THE ALINS ARE = {len(alien)}")

print("======================================================================================")

color = []
for el in range(100):
    colors = {"color1" : "black","color2":"green","color3":"red"}
    color.append(colors)

for en in color[:3]:
    if en["color1"] == "black":
            en["color2"] = "pink"
            en["color3"] = "purple"

for en in color[:5]:
    print(en)

print("======================================================================================")

pizza = {
    "crust"  : "normal",
    "tropping" : ["cheese","trping"]
}
print(f"THE BASE OF PIZZA IS {pizza['crust'].title()}")
print("EXTRA:")
for el in pizza["tropping"]:
    print(f"\t{el}")

print("======================================================================================")

lan = {
    "manav" : ["python","c++"],
    "ishant" : ["c#"],
    "salunke" : ["go","c"]
}
for name,la in lan.items():
    print(f"\n{name.title()}")
    for l in la:
        print(f"\t{l.title()}")

print("======================================================================================")