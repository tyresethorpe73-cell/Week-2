persons = [
    {
        "name": "phillip",
        "dob": "2004-12-12",
        "fav_color": "purple"
    },

    {
        "name": "jim",
        "dob": "2004-12-13",
        "fav_color": "red"
    }
]

for person in persons:
    print(person["name"]+"'s fav color is "+ person["fav_color"])
    print(f"{person["name"]}'s favourite color is {person["fav_color"]}")
