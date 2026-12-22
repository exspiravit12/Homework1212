import pickle

music = {
    "depeche mode": ["violator", "music for the masses", "ultra"],
    "massive attack": ["mezzanine", "protection", "blue lines"],
    "the cure": ["disintegration", "pornography"],
    "portishead": ["dummy", "third"],
    "nine inch nails": ["the downward spiral", "with teeth"]
}


def add_artist():
    artist = input("Введите название исполнителя: ").strip().lower()
    album = input("Введите название альбома: ").strip().lower()

    if artist in music:
        music[artist].append(album)
    else:
        music[artist] = [album]

    print("Альбом успешно добавлен!")


def delete_artist():
    artist = input("Введите название исполнителя: ").strip().lower()

    if artist in music:
        del music[artist]
        print("Исполнитель успешно удалён!")
    else:
        print("Исполнитель не найден!")


def find_artist():
    artist = input("Введите название исполнителя: ").strip().lower()

    if artist in music:
        print(music[artist])
    else:
        print("Исполнитель не найден!")


def edit_artist():
    artist = input("Введите название исполнителя: ").strip().lower()

    if artist in music:
        print("Исполнитель есть в списке")
        print(music[artist])

        album = input("Введите название альбома: ").strip().lower()

        if album in music[artist]:
            new_album = input("Введите новое название альбома: ").strip().lower()
            index = music[artist].index(album)
            music[artist][index] = new_album
            print("Альбом успешно отредактирован!")
        else:
            print("Альбом не найден!")
    else:
        print("Исполнитель не найден!")


def save_music():
    with open("music.pkl", "wb") as file:
        pickle.dump(music, file)
    print("Данные успешно сохранены!")


def load_music():
    global music
    try:
        with open("music.pkl", "rb") as file:
            music = pickle.load(file)
        print("Данные успешно загружены!")
    except FileNotFoundError:
        print("Файл не найден, используются исходные данные")


load_music()

while True:
    print("\n1. Добавить альбом")
    print("2. Удалить исполнителя")
    print("3. Найти исполнителя")
    print("4. Редактировать альбом")
    print("5. Сохранить данные")
    print("6. Загрузить данные")
    print("7. Показать всех исполнителей")
    print("0. Выход")

    choice = input("Выберите действие: ")
    if choice == "1":
        add_artist()
    elif choice == "2":
        delete_artist()
    elif choice == "3":
        find_artist()
    elif choice == "4":
        edit_artist()
    elif choice == "5":
        save_music()
    elif choice == "6":
        load_music()
    elif choice == "7":
        print(music)
    elif choice == "0":
        break
    else:
        print("Неверный ввод!")