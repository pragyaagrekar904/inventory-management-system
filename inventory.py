# INVENTORY MANAGEMENT SYSTEM WITH STOCK ANALYSIS
# Domain: Retail / Supply Chain


# 1. CREATE 50 SAMPLE PRODUCTS

names = [
    "Rice", "Wheat", "Sugar", "Salt", "Oil",
    "Milk", "Butter", "Cheese", "Bread", "Biscuits",
    "Soap", "Shampoo", "Toothpaste", "Facewash", "Cream",
    "Detergent", "Cleaner", "Handwash", "Tissue", "Brush",
    "Pen", "Pencil", "Notebook", "Eraser", "Marker",
    "Laptop", "Mouse", "Keyboard", "Headphone", "Charger",
    "Shirt", "Jeans", "Shoes", "Jacket", "T-Shirt",
    "Football", "Bat", "Racket", "Ball", "Sports Bag",
    "Bottle", "Lunch Box", "Clock", "Lamp", "Chair",
    "Table", "Pillow", "Bedsheet", "Curtain", "Sofa"
]

categories = [
    "Grocery", "Dairy", "Personal Care",
    "Cleaning", "Stationery", "Electronics",
    "Clothing", "Sports", "Home"
]

ids = []
prices = []
quantities = []
product_categories = []

# Generate product IDs, prices and quantities

for i in range(50):

    ids.append(i + 1)
    prices.append(100 + i * 10)
    quantities.append(5 + i * 2)
    product_categories.append(categories[i % 9])


# 2. LOAD DATA FROM CSV FILE

try:

    f = open("inventory.csv", "r")
    lines = f.readlines()
    f.close()

    names = []
    ids = []
    product_categories = []
    prices = []
    quantities = []

    for line in lines[1:]:

        data = line.strip().split(",")

        if len(data) == 5:

            ids.append(int(data[0]))
            names.append(data[1])
            product_categories.append(data[2])
            prices.append(float(data[3]))
            quantities.append(int(data[4]))

except FileNotFoundError:

    print("New inventory created with 50 products!")


# 3. MAIN MENU

while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")

    print("1. Display Products")
    print("2. Add Product")
    print("3. Update Product")
    print("4. Sell Product")
    print("5. Low Stock Alert")
    print("6. Stock Analysis")
    print("7. Exit")

    choice = input("Enter your choice: ")


    # 4. DISPLAY ALL PRODUCTS

    if choice == "1":

        print("\nID   NAME   CATEGORY   PRICE   QUANTITY")

        for i in range(len(names)):

            print(
                ids[i], names[i],
                product_categories[i],
                prices[i], quantities[i]
            )


    # 5. ADD NEW PRODUCT

    elif choice == "2":

        name = input("Enter product name: ")
        category = input("Enter category: ")

        try:

            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))

            if price <= 0 or quantity < 0:
                print("Invalid price or quantity!")

            else:

                new_id = max(ids) + 1

                ids.append(new_id)
                names.append(name)
                product_categories.append(category)
                prices.append(price)
                quantities.append(quantity)

                print("Product added successfully!")

        except ValueError:

            print("Enter valid numbers!")


    # 6. UPDATE PRODUCT

    elif choice == "3":

        try:

            pid = int(input("Enter product ID: "))
            found = False

            for i in range(len(ids)):

                if ids[i] == pid:

                    new_quantity = int(input("Enter new quantity: "))

                    if new_quantity >= 0:

                        quantities[i] = new_quantity
                        print("Product updated successfully!")

                    else:
                        print("Invalid quantity!")

                    found = True
                    break

            if found == False:
                print("Product not found!")

        except ValueError:

            print("Enter a valid number!")


    # 7. SELL PRODUCT

    elif choice == "4":

        try:

            pid = int(input("Enter product ID: "))
            found = False

            for i in range(len(ids)):

                if ids[i] == pid:

                    amount = int(input("Enter quantity to sell: "))

                    if amount > 0 and amount <= quantities[i]:

                        quantities[i] -= amount

                        print("Product sold successfully!")
                        print("Remaining stock:", quantities[i])
                        print("Total sale amount:", amount * prices[i])

                    else:

                        print("Insufficient stock or invalid quantity!")

                    found = True
                    break

            if found == False:
                print("Product not found!")

        except ValueError:

            print("Enter a valid number!")


    # 8. LOW STOCK ALERT

    elif choice == "5":

        print("\nLOW STOCK ALERT")

        found = False

        for i in range(len(names)):

            if quantities[i] <= 10:

                print(names[i], "- Only", quantities[i], "left")
                found = True

        if found == False:

            print("No low stock products!")


    # 9. STOCK ANALYSIS

    elif choice == "6":

        category_values = {}
        total_value = 0

        # Calculate stock value of each category

        for i in range(len(names)):

            value = prices[i] * quantities[i]

            total_value += value

            category = product_categories[i]

            if category in category_values:

                category_values[category] += value

            else:

                category_values[category] = value


        print("\nCATEGORY-WISE STOCK ANALYSIS")

        for category in category_values:

            value = category_values[category]

            print(category, "=", value)

            # Simple text bar chart

            print("*" * int(value / 1000))


        print("\nTOTAL INVENTORY VALUE =", total_value)


    # 10. SAVE DATA AND EXIT

    elif choice == "7":

        f = open("inventory.csv", "w")

        f.write("ID,Name,Category,Price,Quantity\n")

        for i in range(len(names)):

            f.write(
                str(ids[i]) + "," +
                names[i] + "," +
                product_categories[i] + "," +
                str(prices[i]) + "," +
                str(quantities[i]) + "\n"
            )

        f.close()

        print("Inventory saved successfully!")
        print("Thank you for using the system!")

        break


    else:

        print("Invalid choice! Try again.")
