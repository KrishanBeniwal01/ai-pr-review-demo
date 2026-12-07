
def calculate_discount(price, discount):
    print("Calculating discount")

    if price > 0:
        return price - (price * discount)

    return 0
