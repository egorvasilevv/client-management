import csv

FILENAME = "clients.csv"

def add_client():
    name = input("Имя: ")
    phone = input("Телефон: ")
    email = input("Email: ")

    with open(FILENAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([name, phone, email])

    print("Клиент добавлен")

def show_clients():
    try:
        with open(FILENAME, encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("Файл клиентов пока пуст")

while True:
    print("1 - Добавить клиента")
    print("2 - Показать клиентов")
    print("0 - Выход")

    choice = input("Выбор: ")

    if choice == "1":
        add_client()
    elif choice == "2":
        show_clients()
    elif choice == "0":
        break


