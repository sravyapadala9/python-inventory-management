# Inventory Management System

products = []

while True:
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Remove Product")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))

        product = {
            "Name": name,
            "Quantity": quantity
        }

        products.append(product)
        print("Product Added Successfully!")

    elif choice == "2":
        if len(products) == 0:
            print("No Products Available.")
        else:
            print("\nProduct List:")
            for product in products:
                print("Product:", product["Name"])
                print("Quantity:", product["Quantity"])
                print("---------------------")

    elif choice == "3":
        search = input("Enter Product Name: ")
        found = False

        for product in products:
            if product["Name"].lower() == search.lower():
                print("\nProduct Found")
                print("Product:", product["Name"])
                print("Quantity:", product["Quantity"])
                found = True
                break

        if not found:
            print("Product Not Found.")

    elif choice == "4":
        remove = input("Enter Product Name to Remove: ")
        found = False

        for product in products:
            if product["Name"].lower() == remove.lower():
                products.remove(product)
                print("Product Removed Successfully!")
                found = True
                break

        if not found:
            print("Product Not Found.")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")