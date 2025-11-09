from pymongo import MongoClient
from pprint import pprint
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Підключення до локальної MongoDB у Docker
client = MongoClient("mongodb://root:example@localhost:27017/")

# База даних "cats_db"
db = client.cats_db
collection = db.cats

#CREATE
#Функція для додавання кількох записів про котів до колекції.

def create_cats():
    db.cats.insert_many([
        {
            "name": 'Lama',
            "age": 2,
            "features": ['ходить в лоток', 'не дає себе гладити', 'сірий'],
        },
        {
            "name": 'Liza',
            "age": 4,
            "features": ['ходить в лоток', 'дає себе гладити', 'білий'],
        },
        {
            "name": 'Boris',
            "age": 12,
            "features": ['ходить в лоток', 'не дає себе гладити', 'сірий'],
        },
        {
            "name": 'Murzik',
            "age": 1,
            "features": ['ходить в лоток', 'дає себе гладити', 'чорний'],
        },
        { 
            "name": 'barsik',
            "age": 3,
            "features": ['ходить в капці', 'дає себе гладити', 'рудий'],
        }
    ])

#READ

#Реалізуйте функцію для виведення всіх записів із колекції.
def print_all_cats():
    result = db.cats.find()
    for doc in result:
        print(doc)

#Реалізуйте функцію, яка дозволяє користувачеві ввести ім'я кота та виводить інформацію про цього кота.
def find_cat_by_name(cat_name):
    result = db.cats.find_one({"name": cat_name})
    if result:
        pprint(result)
    else:
        print(f"No cat found with name: {cat_name}")

#UPDATE

#Створіть функцію, яка дозволяє користувачеві оновити вік кота за ім'ям.
def update_cat_age(cat_name, new_age):
    result = db.cats.find_one({"name": cat_name})
    if result:
        db.cats.update_one({"name": cat_name}, {"$set": {"age": new_age}})
        print(f"Updated age of {cat_name} to {new_age}")
#Створіть функцію, яка дозволяє додати нову характеристику до списку features кота за ім'ям.
def add_feature_to_cat(cat_name, new_feature):
    result = db.cats.find_one({"name": cat_name})
    if result:
        db.cats.update_one({"name": cat_name}, {"$push": {"features": new_feature}})
        print(f"Added feature '{new_feature}' to {cat_name}")

#DELETE

#Реалізуйте функцію для видалення запису з колекції за ім'ям тварини.
def delete_cat_by_name(cat_name):
    result = db.cats.find_one({"name": cat_name})
    if result:
        db.cats.delete_one({"name": cat_name})
        print(f"Deleted cat with name: {cat_name}")

def delete_all_cats():
    db.cats.delete_many({})
    print("Deleted all cats from the collection")

if __name__ == "__main__":
    while True:
        print("\n=== Меню ===")
        print("1. Додати приклади котів")
        print("2. Показати всіх котів")
        print("3. Знайти кота за ім’ям")
        print("4. Оновити вік кота")
        print("5. Додати характеристику коту")
        print("6. Видалити кота за ім’ям")
        print("7. Видалити всіх котів")
        print("0. Вихід")

        choice = input("Вибери дію: ")

        if choice == "1":
            create_cats()
        elif choice == "2":
            print_all_cats()
        elif choice == "3":
            name = input("Введи ім’я кота: ")
            find_cat_by_name(name)
        elif choice == "4":
            name = input("Ім’я кота: ")
            age = int(input("Новий вік: "))
            update_cat_age(name, age)
        elif choice == "5":
            name = input("Ім’я кота: ")
            feature = input("Нова характеристика: ")
            add_feature_to_cat(name, feature)
        elif choice == "6":
            name = input("Ім’я кота: ")
            delete_cat_by_name(name)
        elif choice == "7":
            delete_all_cats()
        elif choice == "0":
            print("Вихід...")
            break
        else:
            print("Невірний вибір")