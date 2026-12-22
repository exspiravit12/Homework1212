import pickle

countries = {
    "россия": "москва",
    "япония": "токио",
    "китай": "пекин",
    "сша": "вашингтон"
}

def add_country():
    country = input("Введите название страны: ").strip().lower()
    capital = input("Введите название столицы: ").strip().lower()
    countries[country] = capital
    print("Страна успешно добавлена!")

def delete_country():
    country = input("Введите название страны: ").strip().lower()

    if country in countries:
        del countries[country]
        print("Страна успешно удалена!")
    else:
        print("Страна не найдена!")

def find_country():
    country = input("Введите название страны: ").strip().lower()

    if country in countries:
        print(countries[country])
    else:
        print("Страна не найдена!")

def edit_country():
    country = input("Введите название страны: ").strip().lower()

    if country in countries:
        print("Страна есть в списке")
        capital = input("Введите название столицы: ").strip().lower()
        countries[country] = capital
        print("Страна успешно отредактирована")
    else:
        print("Страна не найдена!")

def save_countries():
    with open("countries.pkl", "wb") as file:
        pickle.dump(countries, file)
    print("Данные успешно сохранены!")

def load_countries():
    global countries
    try:
        with open("countries.pkl", "rb") as file:
            countries = pickle.load(file)
        print("Данные успешно загружены!")
    except FileNotFoundError:
        print("Файл не найден, используются исходные данные")

load_countries()

while True:
    print("\n1. Добавить страну")
    print("2. Удалить страну")
    print("3. Найти страну")
    print("4. Редактировать страну")
    print("5. Сохранить данные")
    print("6. Загрузить данные")
    print("7. Показать все страны")
    print("0. Выход")

    choice = input("Выберите действие: ")
    if choice == "1":
        add_country()
    elif choice == "2":
        delete_country()
    elif choice == "3":
        find_country()
    elif choice == "4":
        edit_country()
    elif choice == "5":
        save_countries()
    elif choice == "6":
        load_countries()
    elif choice == "7":
        print(countries)
    elif choice == "0":
        break
    else:
        print("Неверный ввод!")

