item1 = input("Item 1: ")
item2 = input("Item 2: ")
item3 = input("Item 3: ")

basket = [item1, item2, item3]

basket.append("bread")
basket.pop(0)

print("Basket:", basket)
print("Items:", len(basket))
