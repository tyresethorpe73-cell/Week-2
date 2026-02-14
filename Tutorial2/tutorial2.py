# Q1). Lookup with a fallback
def print_item_price(price_map, item_name):
    if item_name in price_map:
        price = price_map[item_name]
        print(item_name, "costs", price)
    else:
        print(item_name, "not found")

print_item_price({"bread": 280, "milk": 220, "eggs": 450}, "bread")
print_item_price({"bread": 280, "milk": 220, "eggs": 450}, "eggs")
print_item_price({"bread": 280, "milk": 220, "eggs": 450}, "milk")


# Q2). Update a dict (add or overwrite
scores = {"Kai": 64, "Zara": 91}

def set_student_score(scores, name, score):
    scores[name] = score
    print(scores)


set_student_score(scores, "Kai", 85)
set_student_score(scores, "Mia", 90)

# Q3) Frequency counter
codes = ["OK", "OK", "FAIL", "OK", "WARN", "FAIL"]

def count_codes(codes):
    counts = {}
    
    for code in codes:
        if code in counts:
            counts[code] += 1
        else:
            counts[code] = 1
    print(counts)

count_codes(codes)

#Q4.1) Create a model
from pydantic import BaseModel, Field

class Reading(BaseModel):
    device_id: str
    temperature: float
    humidity: float 
    battery: int = Field(ge=0, le=100)

reading= Reading(
    device_id="sensor_01",
    temperature=27.5,
    humidity=68.2,
    battery=100
)
print(reading)

# Q4.2) Write a function called
def validate_reading(data):
    try:
        reading = Reading(**data)
        print("VALID")
        print(reading)
    except Exception as e:
        print("INVALID")
        print(e)


# Valid data
valid_data = {
    "device_id": "esp32-1",
    "temperature": 28.7,
    "humidity": 61.2,
    "battery": 99
}
# Invalid data
invalid_data = {
    "device_id": "esp32-1",
    "temperature": "hot",
    "humidity": 61.2,
    "battery": 180
}

validate_reading(valid_data)
validate_reading(invalid_data)
# Final version 
