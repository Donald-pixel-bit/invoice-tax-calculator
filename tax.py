def calc_tax(amount, rate=0.075):
    return round(amount * rate, 2)

if __name__ == "__main__":
    print("Sample tax:", calc_tax(1000))
