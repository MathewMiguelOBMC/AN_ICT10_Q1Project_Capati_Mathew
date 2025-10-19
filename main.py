from pyscript import display

#string
restaurant_name="Éclat Nocturne"
owner="Mathew Miguel B. Capati"

#int
year_since= 2025 

#float
tax_rate= 0.08

delivery= True
dine_in= True
take_out= True

#List
product_names= [
    "Lasagna",
    "Pesto",
    "Spaghetti",
    "Baked Mac",
    "Ceasar Salad",
    "Chefs Salad",
    "Waldorf Salad",
    "Italian Caprese Salad" ]

#Tuple
business_hours=("12:00AM","12:00PM")

#Dictionary
menu={
    "Lasagna": 280,
    "Pesto": 260,
    "Spaghetti": 250,
    "Baked Mac": 230,
    "Ceasar Salad": 300,
    "Chefs Salad": 260,
    "Waldorf Salad": 280,
    "Italian Caprese Salad": 320,
}

#Set
common_allergens= {"gluten", "Dairy", "Peanuts"}

display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since: {year_since}", target="since")

display(f"Menu Pricelist", target="heading1")

display(product_names[0], target="prod1")
display(f"P{menu['Lasagna']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"P{menu['Pesto']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"P{menu['Spaghetti']:.2f}", target="price3")

display(product_names[3], target="prod4")
display(f"P{menu['Baked Mac']:.2f}", target="price4")

display(product_names[4], target="prod5")
display(f"P{menu['Ceasar Salad']:.2f}", target="price5")

display(product_names[5], target="prod6")
display(f"P{menu['Chefs Salad']:.2f}", target="price6")

display(product_names[6], target="prod7")
display(f"P{menu['Waldorf Salad']:.2f}", target="price7")

display(product_names[7], target="prod8")
display(f"P{menu['Italian Caprese Salad']:.2f}", target="price8")



