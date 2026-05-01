import json


with open("C:\\Users\\mp041\\Downloads\\json1.json", "r") as file:
    data=json.load(file)
    print(data["students"][0]["skills"])
    assert data["students"][0]["skills"] == ['Java', 'Python', 'Selenium', 'API Testing']






