import csv
import pandas as pd
from tabulate import tabulate
import os

def login():
    os.system('cls')
    lebar = 55
    print("🛒 ================================================= 🛒".center(lebar))
    print("SELAMAT DATANG DI KACHING".center(lebar))
    print("🛒 ================================================= 🛒".center(lebar))

    print("LOGIN".center(lebar))

    user =[]
    with open("user.csv", "r") as data:
        csv_reader = csv.reader(data, delimiter=",")
        next(csv_reader)
        for row in csv_reader:
            user.append({"username": row[0], "password": row[1], "role": row[2]})

    while True:
        username = input("Masukkan Username Anda: ")
        password = input("Masukkan Password Anda: ")
        login_berhasil = False
        for i in user:
            if i["username"] == username and i["password"] == password:
                login_berhasil = True
                print(f"Login Berhasil, Selamat Datang {i['username']}")
                input("Enter untuk melanjutkan...")
                if i["role"] == "owner":
                    menu_owner()
                else:
                    menu_kasir()
                break
        if login_berhasil == False:
            print("Username atau Password Salah")
            input("Tekan Enter untunk coba lagi...")
            os.system('cls')

def menu_owner():
    pass  #sementara pass dlu biar ngga eror

def menu_kasir():
    pass

login()