pet = {"name": "Rex", "age": 3}

pet["age"] = 4
pet["owner"] = "Ana"
print(pet)

del pet["name"]
last = pet.pop("owner")
print(last, len(pet))
