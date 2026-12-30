capitals = {
    "France": "Paris",
    "Germany": "Berlin",
}

# Nested List in Dictionary

#travel_log = {
#    "France": ["Paris", "Lille", "Dijon"],
#    "Germany": ["Frankfurt", "Berlin"],
#}

# print Lille
# print(travel_log["France"][1])

# print the letter D
nested_list = ["A", "B", ["C", "D"]]
#print(nested_list[2][1])  #You have to add another square brackets to get access to the nested list '["C", "D"]'.

travel_log = {
    "France": {
        "cities_visited": ["Paris", "Lille", "Marseille"],
        "total_visits": 12
    },
    "Germany": {
        "cities_visited": ["Berlin", "Hamburg", "Stuttgart"],
        "total_visits": 5
    },
}

print(travel_log["Germany"]["cities_visited"][2])