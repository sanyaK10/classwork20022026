contacts = {}
while True:
    print("\n1 - додати")
    print("2 - видалити")
    print("3 - змінити")
    print("4 - показати всі")
    print("0 - вихід")
    choice = input("Ваш вибір: ")
    if choice == "1":
        name = input("Ім'я: ")
        phone = input("Телефон: ")
        contacts[name] = phone
    elif choice == "2":
        name = input("Ім'я для видалення: ")
        if name in contacts:
            del contacts[name]
    elif choice == "3":
        name = input("Ім'я для зміни: ")
        if name in contacts:
            phone = input("Новий телефон: ")
            contacts[name] = phone
    elif choice == "4":
        print(contacts)
    elif choice == "0":
        break
