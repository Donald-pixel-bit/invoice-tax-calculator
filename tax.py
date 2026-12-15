import json

def calc_region_tax(amount, region="NG"):
    with open("rates.json") as f:
        rates = json.load(f)
    rate = rates.get(region, 0.0)
    return round(amount * rate, 2)

if __name__ == "__main__":
    assert calc_region_tax(1000, "NG") == 75.0
    assert calc_region_tax(1000, "UK") == 200.0
    print("Regional tax calculations passed!")
