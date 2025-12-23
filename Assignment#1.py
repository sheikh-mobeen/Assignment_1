def nested_sum(lst):
    total = 0
    for element in lst:
        if isinstance(element, list):
            total = total + nested_sum(element)
        else:
            total = total + element
    return total

lst = [1, [2, [3, 4], 5], 6]
print(nested_sum(lst))

def max_product(products):
    max_price = 0
    max_item = ""

    for category in products:
        for item in products[category]:
            if products[category][item] > max_price:
                max_price = products[category][item]
                max_item = item

    print(max_item, max_price)

products = {
    "Electronics": {"Laptop": 1200, "Phone": 800},
    "Clothes": {"Shirt": 50, "Shoes": 100},
    "Grocery": {"Rice": 20, "Milk": 10}
}

max_product(products)

def frequency_count(lst, freq=None):
    if freq is None:
        freq = {}

    for element in lst:
        if isinstance(element, list):
            frequency_count(element, freq)
        else:
            if element in freq:
                freq[element] = freq[element] + 1
            else:
                freq[element] = 1
    return freq

lst = [1, [2, [3, 2, 4], 5, 1], 6]
print(frequency_count(lst))

