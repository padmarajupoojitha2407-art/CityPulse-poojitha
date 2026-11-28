#dictionary inside dictionary

employees = {
    "emp1": {
        "name": "Kavya",
        "role": "Designer"
    },
    "emp2": {
        "name": "Arjun",
        "role": "Developer"
    }
}
print(employees)
print(employees["emp2"]["role"])


#lists

fruits = ["Mango", "Banana", "Apple", "Grapes"]
fruits.append("Orange")
fruits.remove("Banana")
print("My fruits:", fruits)


#tuples
city = ("Mysuru", 560001, "Karnataka", 560001)
print("City:", city)
print("Count:", city.count(560001))
print("Index:", city.index("Karnataka"))


#set
colors = {"Red", "Blue", "Green", "Red"}
colors.add("Yellow")
print("My colors:", colors)