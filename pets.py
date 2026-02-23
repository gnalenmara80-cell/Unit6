#Name: Gnalen Mara
#Date: 2/22/2026
#class: CSCI-1511
#purpose: This program stores pets in dictionary, place them in a list and output the detailed 
#for each pet

pet1 = {"amimal": "Cat", "owner": "Gnalen Mara", "age": "3 years", "color": "white"}
pet2 = {"amimal": "Dog", "owner": "Martins", "age": "5 years", "color": "black"}
pet3 = {"amimal": "Rabbit", "owner": "Smith", "age": "2 years", "color": "brown"}
pets = [pet1, pet2, pet3]
for pet in pets:
    print("Here is what I know about this pet:")
    print("Animal: " + pet["amimal"])
    print("Owner: " + pet["owner"])
    print("Age: " + pet["age"])
    print("Color: " + pet["color"])
    print("\n")