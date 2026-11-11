import csv
import pandas as pd
from tabulate import tabulate
import os

def baca_user():
    user = []
    try:
        with open("user.csv", "r") as data:
            csv_reader = csv.reader(data, delimiter=",")
            next(csv_reader)
            for row in csv_reader:
                user.append({"username": row[0], "password": row[1], "role": row[2]})
    except FileNotFoundError:
        print("File user.csv tidak ditemukan")
    return user

def tampilan_awal():
    os.system('cls')
    lebar = 55
    print("🛒 ================================================= 🛒".center(lebar))
    print("KACHING".center(lebar))
    print("🛒 ================================================= 🛒".center(lebar))

def login():
    user = baca_user()
    if not user:
        return

    while True:
        lebar = 55
        tampilan_awal()
        print("LOGIN".center(lebar))
        username = input("\nMasukkan Username Anda: ")
        password = input("Masukkan Password Anda: ")
        for i in user:
            if i["username"] == username and i["password"] == password:
                login_berhasil = True
                print(f"Login Berhasil, Selamat Datang {i['username']}")
                input("Enter untuk melanjutkan...")
                if i["role"] == "owner":
                    menu_owner()
                else:
                    menu_kasir()
                return
        print("Username atau Password Salah")
        input("Tekan Enter untuk coba lagi...")
        os.system('cls')

def transaksi():
    os.system('cls')
    menu = pd.read_csv("menu.csv")
    penjualan = pd.read_csv("penjualan.csv")

    tampilkan_menu = menu.copy()
    tampilkan_menu.index += 1
    print("\nDaftar Menu Kafe Kaching:")
    print(tabulate(tampilkan_menu, headers='keys', tablefmt='fancy_grid'))

def rekap_penjualan():
    pass

def logout():
    pass

def menu_owner():
    pass 

def menu_kasir():
    while True:
        os.system('cls')
        tampilan_awal()
        lebar = 55
        print("MENU UTAMA (KASIR)".center(lebar))
        print("1. Transaksi")
        print("2. Rekap Penjualan")
        print("3. Logout")

        pilihan = input("Pilih Menu (1/2/3): ")

        if pilihan == "1":
            os.system('cls')
            transaksi()
        elif pilihan == "2":
            os.system('cls')
            rekap_penjualan()
        elif pilihan == "3":
            os.system('cls')
            logout()
        else:
            os.system('cls')
            print("Menu Tidak Tersedia")
            input("Enter untuk melanjutkan...")

login()