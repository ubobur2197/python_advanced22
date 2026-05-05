import os

def rekursiv_korish(dir):
    for file in os.listdir(dir):
        path = os.path.join(dir, file)
        if os.path.isfile(path):
            print(f"File: {path}")
        elif os.path.isdir(path):
            print(f"Directory: {path}")
            rekursiv_korish(path)

def fayl_tizimi_korish():
    current_dir = os.getcwd()
    print(f"Fayl tizimi: {current_dir}")
    rekursiv_korish(current_dir)

def asosiy():
    fayl_tizimi_korish()

if __name__ == "__main__":
    asosiy()

import shutil

def fayl_kopiya_qilish(manba, target):
    try:
        shutil.copy(manba, target)
        print(f"Fayl kopiya qilindi: {manba} -> {target}")
    except Exception as e:
        print(f"Fayl kopiya qilish xatosi: {e}")

def fayl_kutubxona_kopiya_qilish(manba, target):
    try:
        shutil.copytree(manba, target)
        print(f"Fayl kutubxona kopiya qilindi: {manba} -> {target}")
    except Exception as e:
        print(f"Fayl kutubxona kopiya qilish xatosi: {e}")

def fayl_ochish(file_name):
    try:
        with open(file_name, "r") as file:
            content = file.read()
            print(content)
    except Exception as e:
        print(f"Fayl ochish xatosi: {e}")

def fayl_yozish(file_name, content):
    try:
        with open(file_name, "w") as file:
            file.write(content)
            print(f"Fayl yozildi: {file_name}")
    except Exception as e:
        print(f"Fayl yozish xatosi: {e}")

def fayl_tizimi_boshqarish():
    while True:
        print("\nFayl tizimi boshqarish:")
        print("1. Fayl kopiya qilish")
        print("2. Fayl kutubxona kopiya qilish")
        print("3. Fayl ochish")
        print("4. Fayl yozish")
        print("5. Chiqish")
        choice = input("Tanlang: ")
        if choice == "1":
            manba = input("Manba fayl: ")
            target = input("Target fayl: ")
            fayl_kopiya_qilish(manba, target)
        elif choice == "2":
            manba = input("Manba fayl kutubxona: ")
            target = input("Target fayl kutubxona: ")
            fayl_kutubxona_kopiya_qilish(manba, target)
        elif choice == "3":
            file_name = input("Fayl nomi: ")
            fayl_ochish(file_name)
        elif choice == "4":
            file_name = input("Fayl nomi: ")
            content = input("Fayl mazmuni: ")
            fayl_yozish(file_name, content)
        elif choice == "5":
            break
        else:
            print("Noto'g'ri tanlov!") 

def asosiy_dastur():
    fayl_tizimi_korish()
    fayl_tizimi_boshqarish()

if __name__ == "__main__":
    asosiy_dastur()