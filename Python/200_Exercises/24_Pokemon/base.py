import requests

name = input("What type of poemon would you like? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/" + name).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
height = str(pokemon["height"])
weight = str(pokemon["weight"])
face = str(pokemon["base_experience"])
dense = str(pokemon["order"])
print(name)
print("Type: " + pokemon["types"][0]["type"]["name"])
print("Height: " + height)
print("Weight: " + weight)
print("Base Experience: " + face)
print("Order: " + dense)