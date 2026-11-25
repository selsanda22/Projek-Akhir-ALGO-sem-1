import csv
import pandas as pd
import os
from datetime import date, datetime, timedelta
from tabulate import tabulate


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
                    menu_kasir(username)
                return
        print("Username atau Password Salah")
        input("Tekan Enter untuk coba lagi...")
        os.system('cls')

#MENU OWNER
def menu_owner():
    while True:
        tampilan_awal()
        print("MENU UTAMA OWNER".center(55))
        print("\n1. profil owner")
        print("2. Kelola akun kasir")
        print("3. Ketersediaan Stok")
        print("4. Kelola Menu")
        print("5. Rekap Penjualan")
        print("6. Logout")
        pilih = input("\nPilih menu: ")

        if pilih == "1":
            profil_owner() 
        elif pilih == "2":
            kelola_kasir
        elif pilih == "3":
            kelola_stok()
        elif pilih == "4":
            kelola_menu()
        elif pilih == "5":
            rekap_penjualan_owner()
        elif pilih == "6":
            print("Logout berhasil.")
            input("Enter untuk kembali ke login...")
            login()
            return
        else:
            print("Pilihan tidak valid!")
            input("Enter untuk melanjutkan...")

stok_awal = 50

# ---------- Fungsi bantu (baca/tulis file) ----------

def simpan_user(user):
    with open("user.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["username", "password", "role"])
        for u in user:
            w.writerow([u["username"], u["password"], u["role"]])


def baca_menu():
    """menu.csv: nama,harga,stok"""
    menu = []
    try:
        with open("menu.csv", "r") as f:
            r = csv.reader(f)
            next(r)
            for row in r:
                menu.append({"nama": row[0], "harga": int(row[1]), "stok": int(row[2])})
    except FileNotFoundError:
        print("File menu.csv tidak ditemukan")
    return menu


def simpan_menu(menu):
    with open("menu.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nama", "harga", "stok"])
        for m in menu:
            w.writerow([m["nama"], m["harga"], m["stok"]])


def input_angka(pesan):
    """Minta input angka bulat, ulangi sampai valid."""
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input harus berupa angka!")


def input_tanggal(pesan):
    while True:
        tgl = input(pesan)
        bagian = tgl.split("-")
        if (len(bagian) == 3 and len(bagian[0]) == 4 and len(bagian[1]) == 2
                and len(bagian[2]) == 2 and all(b.isdigit() for b in bagian)
                and 1 <= int(bagian[1]) <= 12 and 1 <= int(bagian[2]) <= 31):
            return tgl
        else:
            print("Format salah! Gunakan YYYY-MM-DD, contoh 2026-11-11")
# ---------- 1. Profil Owner ----------

def cari_owner(user):
    for u in user:
        if u["role"] == "owner":
            return u
    return None


def profil_owner():
    while True:
        tampilan_awal()
        print("PROFIL OWNER".center(55))
        print("\n1. Lihat Profil")
        print("2. Ubah Username")
        print("3. Ubah Password")
        print("4. Kembali")
        pilih = input("\nPilih Menu (1-4): ").strip()

        if pilih == "1":
            lihat_profil_owner()
        elif pilih == "2":
            ubah_username_owner()
        elif pilih == "3":
            ubah_password_owner()
        elif pilih == "4":
            return
        else:
            print("\nPilihan Tidak Valid!")
            input("Tekan Enter Untuk Kembali...")


def lihat_profil_owner():
    user = baca_user()
    akun = cari_owner(user)
    tampilan_awal()
    print("PROFIL ANDA".center(55))

    if akun is None:
        print("\nData owner tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return

    print(f"\nUsername: {akun['username']}")
    print(f"Role    : {akun['role']}")
    print(f"Password: {'*' * len(akun['password'])}")

    while True:
        lihat = input("\nLihat Password (y/t): ").lower().strip()
        if lihat == "y":
            print(f"Password: {akun['password']}")
            break
        elif lihat == "t":
            break
        print("Input harus y atau t")
    input("\nTekan Enter untuk kembali...")


def ubah_username_owner():
    user = baca_user()
    akun = cari_owner(user)
    tampilan_awal()
    print("UBAH USERNAME OWNER".center(55))

    if akun is None:
        print("\nData owner tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return

    print(f"\nUsername saat ini: {akun['username']}")

    while True:
        pw = input("\nMasukkan Password Anda (0 untuk batal): ")
        if pw == "0":
            return
        elif pw == akun["password"]:
            break
        print("Password Salah")

    while True:
        username_baru = input("Masukkan Username Baru (0 untuk batal): ").strip()
        if username_baru == "0":
            return
        if username_baru == "":
            print("Username tidak boleh kosong!")
            continue
        if username_baru == akun["username"]:
            print("Username baru tidak boleh sama dengan yang lama")
            continue

        dipakai = False
        for u in user:
            if u is not akun and u["username"] == username_baru:
                dipakai = True
                break
        if dipakai:
            print("Username sudah digunakan!")
            continue
        break

    akun["username"] = username_baru
    simpan_user(user)
    print("\nUsername berhasil diubah!")
    input("Tekan Enter untuk kembali...")


def ubah_password_owner():
    user = baca_user()
    akun = cari_owner(user)
    tampilan_awal()
    print("UBAH PASSWORD OWNER".center(55))

    if akun is None:
        print("\nData owner tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return

    pw_lama = akun["password"]

    while True:
        pw = input("\nMasukkan Password Lama (0 untuk batal): ")
        if pw == "0":
            return
        elif pw == pw_lama:
            print("Password benar!")
            break
        print("Password Lama Salah")

    while True:
        pw_baru = input("Masukkan Password Baru (0 untuk batal): ").strip()
        if pw_baru == "0":
            return
        if pw_baru == "":
            print("Password tidak boleh kosong atau spasi")
            continue
        if pw_baru == pw_lama:
            print("Password baru tidak boleh sama dengan password lama")
            continue

        dipakai = False
        for u in user:
            if u is not akun and u["password"] == pw_baru:
                dipakai = True
                break
        if dipakai:
            print("Password sudah dipakai akun lain, pilih yang lain!")
            continue
        break

    # konfirmasi
    while True:
        ulang = input("Ulangi Password Baru: ").strip()
        if ulang == pw_baru:
            break
        print("Password tidak cocok, coba lagi")

    akun["password"] = pw_baru
    simpan_user(user)
    print("\nPassword berhasil diubah!")
    input("Tekan Enter untuk kembali...")

# ---------- 1. Kelola Akun Kasir ----------

def kelola_kasir():
    while True:
        tampilan_awal()
        print("KELOLA AKUN KASIR".center(55))
        print("\n1. Lihat Data Akun Kasir")
        print("2. Tambah Akun Kasir")
        print("3. Hapus Akun Kasir")
        print("4. Ubah Akun Kasir")
        print("5. Kembali")
        pilih = input("\nPilih Menu (1-5): ")
        if pilih == "1":
            lihat_kasir()
        elif pilih == "2":
            tambah_kasir()
        elif pilih == "3":
            hapus_kasir()
        elif pilih == "4":
            ubah_kasir()
        elif pilih == "5":
            return
        else:
            print ("\nPilihan Tidak Valid!")
            input("Tekan Enter Untuk Kembali...")
        
def lihat_kasir():
    user = baca_user()
    tampilan_awal()
    print("DATA AKUN KASIR".center(40))
    data_kasir = []
    for u in user:
        if u["role"] == "kasir":
            data_kasir.append([u["username"], u["password"], u["role"]])
    if data_kasir:
        print(tabulate(data_kasir, headers=["Username", "Password", "Role"],
                       tablefmt="fancy_grid", disable_numparse=True))
    else:
        print("\nBelum Ada Akun Kasir!")
    input("\nTekan Enter Untuk Kembali...")

def tambah_kasir():
    user = baca_user()
    tampilan_awal()
    print("TAMBAH AKUN KASIR".center(40))
    while True:
        username = input("\nMasukkan Username Baru (0 untuk kembali): ").strip()
        if username == "":
            print("Username Tidak Boleh Kosong!")
            continue
        if username == "0":
            return
        username_sama = False
        for u in user:
            if u["username"] == username:
                username_sama = True
                break
        if username_sama:
            print("Username Sudah Digunakan!")
        else:
            break
    while True:
        password = input("Masukkan Password: ").strip()
        if password == "":
            print("Password Tidak Boleh Kosong!")
            continue
        password_sama = False
        for u in user:
            if u["password"] == password:
                password_sama = True
                break
        if password_sama:
            print("Password Sudah Digunakan!")
        else:
            break
    user.append({"username": username, "password": password, "role": "kasir"})
    simpan_user(user)
    print("\nAkun Kasir Berhasil Ditambahkan!")
    input("Tekan Enter Untuk Kembali...")

def hapus_kasir():
    user = baca_user()
    while True:
        tampilan_awal()
        print("HAPUS AKUN KASIR".center(40))
        data_kasir = []
        for u in user:
            if u["role"] == "kasir":
                data_kasir.append([u["username"], u["role"]])
        if not data_kasir:
            print("\nTidak Ada Akun Kasir Yang Dihapus!")
            input("Tekan Enter Untuk Mencoba Kembali...")
            return
        print (tabulate(data_kasir, headers=["Username", "Role"],
                        tablefmt="fancy_grid", disable_numparse=True))
        username = input("\nMasukkan Username Yang Ingin Dihapus(0 untuk kembali): ")
        if username == "0":
            return
        akun_ditemukan = False
        for u in user:
            if u["username"] == username and u["role"] == "kasir":
                akun_ditemukan = True
                user.remove(u)
                break
        if akun_ditemukan:
            simpan_user(user)
            print("\nAkun Kasir Berhasil Dihapus!")
            input("Tekan Enter Untuk Kembali...")
            return
        else:
            print("\nUsername Tidak Ditemukan!")
            input("Tekan Enter Untuk Mencoba Kembali...")
            
def ubah_kasir():
    user  = baca_user()
    while True:
        tampilan_awal()
        print("UBAH AKUN KASIR".center(40))
        data_kasir = []
        for u in user:
            if u["role"] == "kasir":
                data_kasir.append([u["username"], u["role"]])
        if not data_kasir:
            print("Tidak Ada Akun Kasir Yang Dapat Diubah!")
            input("Tekan Enter Untuk Kembali...")
        print(tabulate(data_kasir, headers=["Username", "Role"],
                       tablefmt="fancy_grid", disable_numparse=True))
        username = input("\nMasukkan Username Yang Ingin Diubah (0 untuk kembali): ")
        if username == "0":
            return
        akun_ditemukan = False
        for u in user:
            if u["username"] == username and u["role"] == "kasir":
                akun_ditemukan = True
                print("\nData Akun Saat Ini")
                print("Username: ", u["username"])
                print("Password: ", u["password"])
                username_baru = input("\nMasukkan Username Baru (kosongkan jika tidak ingin mengubah): ").strip()
                password_baru = input("Masukkan Password Baru (kosongkan jika tidak ingin mengubah): ").strip()
                if username_baru == "":
                    username_baru = u["username"]
                elif password_baru == "":
                    password_baru = u["password"]
                username_sama = False
                for akun in user:
                    if akun["username"] == username_baru and akun != u:
                        username_sama = True
                        break
                if username_sama:
                    print("\nUsername Sudah Digunakan!")
                    input("Tekan Enter Untuk Mencoba Kembali...")
                    return
                password_sama = False
                for akun in user:
                    if akun["password"] == password_baru and akun != u:
                        password_sama = True
                        break
                if password_sama:
                    print("\nPassword Sudah Digunakan!")
                    input("Tekan Enter Untuk Mencoba Kembali...")
                    return
                u["username"] = username_baru
                u["password"] = password_baru
                simpan_user(user)
                print("\nAkun Kasir Berhasil Diubah!")
                input("Tekan Enter Untuk Kembali...")
        if not akun_ditemukan:
            print("\nUsername Tidak Ditemukan!")
            input("Tekan Enter Untuk Mencoba Kembali...")


# ---------- 3. Ketersediaan Stok ----------

def kelola_stok():
    while True:
        tampilan_awal()
        print("KETERSEDIAAN STOK".center(55))
        print("\n1. Tambah Stok\n2. Kurangi Stok\n3. Saran Stok Besok\n4. Kembali")
        pilih = input("Pilih: ")

        if pilih == "1":
            tambah_stok()
        elif pilih == "2":
            kurangi_stok()
        elif pilih == "3":
            saran_stok()
        elif pilih == "4":
            return
        else:
            print("Pilihan tidak valid!")
        input("Enter untuk melanjutkan...")

# ---------- 1. Tambah Stok ----------

def tambah_stok():
    os.system('cls')
    tampilan_awal()
    print("Tambah Stok".center(55))
    menu = baca_menu()
    print(tabulate([[i + 1, m["nama"], m["stok"]] for i, m in enumerate(menu)],
                   headers=["No", "Menu", "Stok"], tablefmt="fancy_grid"))
    nama = input("Nama menu: ")
    target = None
    for m in menu:
        if m["nama"] == nama.title():
            target = m
        break
    if target is None:
        print("Menu tidak ditemukan!")
    else:
        jumlah = input("Jumlah: ")
        if not jumlah.isdigit():
            print("Input harus berupa angka")
            return
        jumlah = int(jumlah)
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
        else:
            target["stok"] += jumlah
            simpan_menu(menu)
            print("Stok berhasil ditambah.")

# ---------- 2. Kurangi Stok ----------

def kurangi_stok():
    os.system('cls')
    tampilan_awal()
    print("Tambah Stok".center(55))
    menu = baca_menu()
    print(tabulate([[i + 1, m["nama"], m["stok"]] for i, m in enumerate(menu)],
                   headers=["No", "Menu", "Stok"], tablefmt="fancy_grid"))
    nama = input("Nama menu: ")
    target = None
    for m in menu:
        if m["nama"] == nama.title():
            target = m
            break
    if target is None:
        print("Menu tidak ditemukan!")
    else:
        jumlah = input("Jumlah: ")
        if not jumlah.isdigit():
            print("input harus berupa angka")
            return
        jumlah = int(jumlah)
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
        elif jumlah > target["stok"]:
             print("Stok tidak cukup untuk dikurangi!")
        else:
            target["stok"] -= jumlah
            simpan_menu(menu)
            print("Stok berhasil dikurangi.")

# ---------- 3. Saran Stok Besok ----------

jendela_hari = 7
buffer_persen = 10


def baca_penjualan():
    hasil = {}
    try:
        with open("penjualan.csv", "r", newline="") as f:
            for row in csv.DictReader(f):
                bagian = row["tanggal"][:10].split("-")
                tgl = date(int(bagian[0]), int(bagian[1]), int(bagian[2]))
                kunci = (row["menu"].lower(), tgl)
                hasil[kunci] = hasil.get(kunci, 0) + int(row["jumlah"])
    except FileNotFoundError:
        print("Belum ada data penjualan!")
    return hasil


def hitung_saran(m, penjualan, hari_ini):
    kemarin = hari_ini - timedelta(days=1)
    tgl_jual = [t for (nama, t) in penjualan if nama == m["nama"].lower()]
    if not tgl_jual:
        return stok_awal, "belum ada penjualan, pakai stok awal"
    awal = max(min(tgl_jual), kemarin - timedelta(days=jendela_hari - 1))
    pembagi = (kemarin - awal).days + 1

    if pembagi <= 0:
        return stok_awal, "menu baru, pakai stok awal"

    total = 0
    for i in range(pembagi):
        total += penjualan.get((m["nama"].lower(), awal + timedelta(days=i)), 0)

    saran = -(-(total * (100 + buffer_persen)) // (pembagi * 100))

    ket = f"rata-rata {total / pembagi:.1f}/hari dari {pembagi} hari"
    if pembagi < jendela_hari:
        ket += " (perkiraan kasar)"
    if total == 0:
        ket += ", tidak laku"
    return saran, ket


def saran_stok():
    tampilan_awal()
    print("SARAN STOK BESOK".center(55))
    menu = baca_menu()
    penjualan = baca_penjualan()
    hari_ini = date.today()
    berubah = False

    for m in menu:
        saran, ket = hitung_saran(m, penjualan, hari_ini)
        selisih = saran - m["stok"]
        print(f"\n{m['nama']}: stok {m['stok']}, saran {saran} ({selisih:+d})")
        print(f"{ket}")
        if selisih == 0:
            continue
        while True:
            jawab = input("  Terapkan? (y/n): ").strip().lower()
            if jawab == "y":
                m["stok"] = saran
                berubah = True
                break
            elif jawab == "n":
                break
            else:
                print("  Input tidak valid! Ketik y atau n.")

    if berubah:
        simpan_menu(menu)
        print("\nStok berhasil diperbarui.")
    else:
        print("\nTidak ada perubahan stok.")
    input("\nEnter untuk kembali...")


# ---------- 4. Kelola Menu ----------

def kelola_menu():
    while True:
        tampilan_awal()
        print("KELOLA MENU".center(55))
        print("\n1. Lihat daftar Menu")
        print("2. Tambah Menu")
        print("3. Hapus Menu")
        print("4. Ubah Menu")
        print("5. Kembali")
        pilih = input("\nPilih Menu (1-5): ")
        if pilih == "1":
            lihat_menu()
        elif pilih == "2":
            tambah_menu()
        elif pilih == "3":
            hapus_menu()
        elif pilih == "4":
            ubah_menu()
        else:
            print("\nPilihan Tidak Valid!")
            input("Tekan Enter Untuk Kembali...")
            
def lihat_menu():
    menu = baca_menu()
    tampilan_awal()
    print("DAFTAR MENU".center(40))
    if menu:
        tabel = []
        nomor = 1
        for m in menu:
            tabel.append([nomor, m["nama"], m["harga"], m["stok"]])
            nomor += 1
        print(tabulate(tabel, headers=["No", "Menu", "Harga", "Stok"],
                       tablefmt="fancy_grid"))
    else:
        print("\nBelum Ada Menu Yang Tersedia!")
    input("Tekan Enter Untuk Kembali...")

def tambah_menu():
    menu = baca_menu()
    tampilan_awal()
    print("TAMBAH MENU".center(40))
    while True:
        nama = input("\nMasukkan Nama Menu: ")
        if nama == "":
            print("Nama Menu Tidak Boleh Kosong!")
            continue
        nama_sama = False
        for m in menu:
            if m["nama"].lower() == nama.lower():
                nama_sama = True
                break
        if nama_sama:
            print("Nama Menu Sudah Tersedia!")
        else:
            break
    while True:
        harga = int(input("Masukkan Harga Menu: "))
        if harga <= 0:
            print("Harga harus lebih dari 0!")
        else:
            break
    while True:
        stok = int(input("Masukkan Stok Awal: "))
        if stok < 0:
            print("Stok Tidak Boleh Kurang Dari 0!")
        else:
            break
    menu.append({"nama": nama, "harga": harga, "stok": stok})
    simpan_menu(menu)
    print("\nMenu Berhasil Ditambahkan!")
    input("Tekan Enter Untuk Kembali...")
    
def hapus_menu():
    menu = baca_menu()
    while True:
        tampilan_awal()
        print("HAPUS MENU".center(40))
        if not menu:
            print("\nBelum Ada Menu Yang Dapat Dihapus!")
            input("Tekan Enter Untuk Kembali...")
            return
        tabel = []
        nomor = 1
        for m in menu:
            tabel.append([nomor, m["nama"], m["harga"], m["stok"]])
            nomor += 1
        print(tabulate(tabel, headers=["No", "Menu", "Harga", "Stok"],
                       tablefmt="fancy_grid"))
        nama = input("\nMasukkan Nama Menu Yang Ingin Dihapus: ")
        menu_ditemukan = False
        for m in menu:
            if m["nama"].lower() == nama.lower():
                menu_ditemukan = True
                menu.remove(m)
                break
        if menu_ditemukan:
            simpan_menu(menu)
            print("\nMenu Berhasil Dihapus!")
            input("Tekan Enter Untuk Kembali...")
            return
        else:
            print("\nMenu Tidak Ditemukan!")
            input("Tekan Enter Untuk Mencoba Kembali...")

def ubah_menu():
    menu = baca_menu()
    while True:
        tampilan_awal()
        print("UBAH MENU".center(40))
        if not menu:
            print("\nBelum Ada Menu Yang Dapat Diubah!")
            input("Tekan Enter Untuk Kembali...")
            return
        tabel = []
        nomor = 1
        for m in menu:
            tabel.append([nomor, m["nama"], m["harga"], m["stok"]])
            nomor += 1
        print(tabulate(tabel, headers=["No", "Menu", "Harga", "Stok"],
                       tablefmt="fancy_grid"))
        nama = input("\nMasukkan Nama Menu Yang Ingin Diubah: ")
        menu_ditemukan = False
        for m in menu:
            if m["nama"].lower() == nama.lower():
                menu_ditemukan = True
                print("\nData Menu Saat Ini")
                print("Nama: ", m["nama"])
                print("Harga: ", m["harga"])
                nama_baru = input("\nMasukkan Nama Menu Baru: ")
                harga_baru = int(input("Masukkan Harga Menu Baru (kosongkan jika tetap): "))
                if nama_baru == "":
                    nama_baru = m["nama"]
                if harga_baru == "":
                    harga_baru = m["harga"]
                else:
                    try:
                        harga_baru = int(harga_baru)
                        if harga_baru <= 0:
                            print("\nHarga Harus Lebih dari 0!")
                            input("Tekan Enter Untuk Kembali...")
                            return
                    except ValueError:
                        print("\nHarga Harus Berupa Angka!")
                        input("Tekan Enter Untuk Kembali...")
                        return
                nama_sama = False
                for menu_lain in menu:
                    if (menu_lain["nama"].lower() == nama_baru.lower() and menu_lain != m):
                        nama_sama = True
                        break
                if nama_sama:
                    print("\nNama Menu Sudah Digunakan!")
                    input("Tekan Enter Untuk Kembali...")
                    return
                m["nama"] = nama_baru
                m["harga"] = harga_baru
                simpan_menu(menu)
                print("\nMenu Berhasil Diubah!")
                input("Tekan Enter Untuk Kembali...")
                return
        if not menu_ditemukan:
            print("\nMenu tidak Ditemukan!")
            input("Tekan Enter Untuk Mencoba Kembali...")

# -------------- 5. Rekap penjualan ------------------


def rekap_penjualan_owner():
    while True:
        tampilan_awal()
        print("REKAP PENJUALAN".center(55))
        print("\n1. Rekap Penjualan Keseluruhan")
        print("2. Rekap Penjualan Tiap Kasir")
        print("3. Hapus Transaksi")
        print("4. Kembali")
        pilih = input("\nPilih Menu (1-4): ")

        if pilih == "1":
            tampil_rekap("Hari", "Tanggal", "REKAP PENJUALAN KESELURUHAN")
        elif pilih == "2":
            tampil_rekap("Kasir", "Kasir", "REKAP PENJUALAN TIAP KASIR")
        elif pilih == "3":
            hapus_transaksi()
        elif pilih == "4":
            return
        else:
            print("\nPilihan Tidak Valid!")
            input("Tekan Enter Untuk Kembali...")


def tampil_rekap(kolom, label, judul):
    tampilan_awal()
    print(judul.center(55))

    try:
        df = pd.read_csv("penjualan.csv")
    except FileNotFoundError:
        print("\nBelum ada data penjualan.")
        input("\nTekan Enter untuk kembali...")
        return

    awal = input_tanggal("\nTanggal awal  (YYYY-MM-DD): ") #DIHAPUS
    akhir = input_tanggal("Tanggal akhir (YYYY-MM-DD): ")
    if awal > akhir:
        print("Tanggal awal tidak boleh lebih besar dari tanggal akhir!")
        input("Tekan Enter untuk kembali...")
        return

    # ambil 10 karakter pertama (YYYY-MM-DD) dari kolom tanggal
    df["Hari"] = df["Tanggal"].astype(str).str[:10]
    df = df[(df["Hari"] >= awal) & (df["Hari"] <= akhir)]

    if df.empty:
        print("\nTidak ada penjualan pada periode tersebut.")
        input("\nTekan Enter untuk kembali...")
        return

    rekap = df.groupby(kolom).agg(
        Transaksi=("Tanggal", "nunique"),
        Terjual=("Jumlah", "sum"),
        Subtotal=("Subtotal", "sum"),
        Diskon=("Diskon", "sum"),
        Total=("Total", "sum"),
    ).reset_index()
    rekap = rekap.rename(columns={kolom: label})

    print()
    print(tabulate(rekap, headers="keys", tablefmt="fancy_grid", showindex=False))
    print(f"\nPeriode             : {awal} s/d {akhir}")
    print(f"Total Transaksi     : {df['Tanggal'].nunique()}")
    print(f"Total Item Terjual  : {df['Jumlah'].sum()}")
    print(f"Total Sebelum Diskon: Rp{df['Subtotal'].sum():,}")
    print(f"Total Diskon        : Rp{df['Diskon'].sum():,}")
    print(f"Total Pendapatan    : Rp{df['Total'].sum():,}")
    input("\nTekan Enter untuk kembali...")


def hapus_transaksi():
    tampilan_awal()
    print("HAPUS TRANSAKSI".center(55))

    try:
        df = pd.read_csv("penjualan.csv")
    except FileNotFoundError:
        print("\nBelum ada data penjualan.")
        input("\nTekan Enter untuk kembali...")
        return

    tgl = input_tanggal("\nTanggal transaksi (YYYY-MM-DD): ")
    harian = df[df["tanggal"].astype(str).str[:10] == tgl]
    if harian.empty:
        print("\nTidak ada transaksi pada tanggal tersebut.")
        input("\nTekan Enter untuk kembali...")
        return

    # satu transaksi = satu waktu (kolom tanggal) yang bisa berisi beberapa baris menu
    daftar = harian.groupby("Tanggal").agg(  #groupby???
        Kasir=("Kasir", "first"),
        Tipe=("Tipe", "first"),
        Item=("Jumlah", "sum"),
        Total=("Total", "sum"),
    ).reset_index()

    tabel = []
    nomor = 1
    for _, r in daftar.iterrows():
        tabel.append([nomor, r["Tanggal"], r["Kasir"], r["Tipe"], r["Item"], r["Total"]])
        nomor += 1
    print()
    print(tabulate(tabel, headers=["No", "Waktu", "Kasir", "Tipe", "Item", "Total"],
                   tablefmt="fancy_grid", disable_numparse=True))

    while True:
        pilih = input("\nPilih No Transaksi yang ingin dihapus (0 untuk batal): ").strip()
        if not pilih.isdigit():
            print("Input harus berupa angka!")
            continue
        pilih = int(pilih)
        if pilih == 0:
            return
        elif pilih > len(daftar):
            print("Transaksi tidak ditemukan")
            continue
        break

    waktu = daftar.iloc[pilih - 1]["Tanggal"]
    detail = df[df["Tanggal"] == waktu]

    print(f"\nDetail Transaksi {waktu}")
    print(tabulate(detail[["Menu", "Jumlah", "Total"]], headers=["Menu", "Jumlah", "Total"],
                   tablefmt="fancy_grid", showindex=False))

    while True:
        yakin = input("\nYakin hapus transaksi ini? (y/t): ").lower().strip()
        if yakin == "y" or yakin == "t":
            break
        print("Input harus berupa y atau t")
    if yakin == "t":
        print("Hapus transaksi dibatalkan")
        input("\nTekan Enter untuk kembali...")
        return

    while True:
        balik = input("Kembalikan stok menu? (y/t): ").lower().strip()
        if balik == "y" or balik == "t":
            break
        print("Input harus berupa y atau t")

    if balik == "y":
        menu = baca_menu()
        for _, r in detail.iterrows():
            for m in menu:
                if m["nama"].lower() == str(r["Menu"]).lower():
                    m["stok"] += int(r["Jumlah"])
                    break
        simpan_menu(menu)

    df = df[df["Tanggal"] != waktu]
    df.to_csv("penjualan.csv", index=False)
    print("\nTransaksi berhasil dihapus!")
    input("Tekan Enter untuk kembali...")

# ======================= MENU KASIR =======================

# ---------- 1. Lihat Profil ----------

def profil(username):
    os.system('cls')
    tampilan_awal()
    print("PROFIL".center(55))
    print("Pilih Menu:")
    print("1. Lihat Profil")
    print("2. Ubah Password")

    pilihan = input("Pilih Menu (1/2): ")

    if pilihan == "1":
        lihat_profil(username)
    elif pilihan == "2":
        ubah_password(username)
    else:
        os.system('cls')
        print("Menu Tidak Tersedia")
        input("Enter untuk melanjutkan...")

def lihat_profil(username):
    os.system('cls')
    tampilan_awal()
    user = baca_user()
    for u in user:
        if u["username"] == username:
            akun = u
            break
    print("Profil Anda".center(55))
    print(f"Username: {akun['username']}")
    print(f"Password: {'*' * len(akun['password'])}")
    lihat = input("\nLihat Password (y/t): ").lower()
    if lihat == "y":
        print(f"\nUsername: {akun['username']}")
        print(f"Password: {akun['password']}")
    elif lihat == "t":
        return
    else:
        print("Input harus y/t")
    input("\nTekan Enter untuk kembali...")

def ubah_password(username):
    os.system('cls')
    tampilan_awal()
    user = baca_user()
    for u in user:
            if u["username"] == username:
                pw_lama = u['password']
                break
    print("Ubah Password".center(55))
    while True:
        pw = input("Maukkan Password Lama Anda (0 untuk batal): ")
        if pw == "0":
            return
        elif pw == pw_lama:
            print("Password benar!")
            break
        print("Password Lama Salah")
    
    while True:
            pw_baru = input("Masukkan Password Baru: ")
            if pw_baru.strip() == "":
                print("Pasword tidak boleh kosong atau spasi")
                continue
            elif pw_baru == pw_lama:
                print("Password tidak boleh sama")
                continue
            dipakai = False
            for u in user:
                if u['username'] != username and u['password'] == pw_baru:
                    dipakai = True
                    break
            if dipakai:
                print("Password sudah dipakai kasir lain, pilih yang lain!")
                continue
            break
    
    for u in user:
        if u['username'] == username:
            u['password'] = pw_baru
            break
    simpan_user(user)
    print("\nPassword berhasil diubah")
    input("Tekan enter untuk kembali ")
    
# ---------- 2. Transaksi ----------

def transaksi(username):
    os.system('cls')
    tampilan_awal()
    print("TRANSAKSI".center(55))

    while True:
        print("Tipe Pesanan")
        print("1. Dine In")
        print("2. Take Away")
        tipe = input("Pilih Tipe Pesanan (1/2): ")
        if tipe == "1" or tipe == "2":
            break
        print("Masukkan Angka 1 atau 2!")

    no_meja = "-"
    tipe_pesanan = "Take Away"
    if tipe == "1":
        tipe_pesanan = "Dine In"
        while True:
            no_meja = input("Masukkan No. Meja: ").strip()
            if no_meja.isdigit():
                break
            print("No Meja Harus Berupa Angka")
    
    menu = pd.read_csv("menu.csv")
    tampilkan_menu = menu.copy()
    tampilkan_menu.index += 1
    print("\nDaftar Menu Kafe Kaching:")
    print(tabulate(tampilkan_menu, headers="keys", tablefmt="fancy_grid"))

    pesanan = []

    while True:
        print(f"\nOrderan Menu ke-{len(pesanan) + 1}")
        try:
            no_menu = int(input("Masukkan No Menu yang ingin Dipesan: "))
            if no_menu <= 0 or no_menu > len(menu):
                print("No Menu tidak Tersedia")
                continue
            jumlah = int(input("Masukkan Jumlah Pesanan: "))
            if jumlah <= 0:
                print("Minimal Pembelian 1 Porsi")
                continue
        except ValueError:
            print("Input Harus Berupa Angka!")
            continue

        idx = no_menu - 1
        stok = int(menu.at[idx, "stok"])
        if stok == 0:
            print("Menu Telah Habis")
            continue
        elif jumlah > stok:
            print(f"Stok kurang, saat ini hanya tersisa {stok} porsi")
            continue

        menu.at[idx, "stok"] = stok - jumlah
        harga = menu.at[idx, "harga"]

        pesanan.append({
            "menu" : menu.at[idx, "nama"],
            "jumlah" : jumlah,
            "harga" : harga,
            "subtotal" : harga * jumlah,
        })
        print("Berhasil Ditambahkan ke Pesanan")

        while True:
            tambah_pesanan = input("Tambah Pesanan? (y/t): ").lower()
            if tambah_pesanan == "y" or tambah_pesanan == "t":
                break
            print("Input Hanya boleh y atau t")
        if tambah_pesanan == "t":
            break

    persen_dsikon = 0
    status_member = "Bukan Member"
    while True:
        member = input("Punya Member? (y/t): ").lower()
        if member == "y" or member == "t":
            break
        print("Input Hanya Boleh y atau t")
    if member == "y":
        while True:
            no_telp = input("Masukkan No. Telpon Member: ").strip()
            if not no_telp.isdigit():
                print("No Telpon harus berupa angka!")
                continue
            break
        data_member = pd.read_csv("member.csv", dtype=str)
        if no_telp in data_member["nomor telpon"]:
            persen_dsikon = 0.05
            status_member = "Member"
        else:
            print("Member tidak ditemukan")

    total_belanja = 0
    for p in pesanan:
        total_belanja += p["subtotal"]

    total_diskon = round(total_belanja * persen_dsikon)
    jumlah_menu = len(pesanan)
    diskon_permenu = total_diskon // jumlah_menu
    sisa = total_diskon % jumlah_menu

    total_akhir = 0
    for i in range(jumlah_menu):
        p = pesanan[i]
        p["diskon"] = diskon_permenu
        if i == jumlah_menu - 1:
            p["diskon"] += sisa
        p["total"] = p["subtotal"] - p["diskon"]
        total_akhir += p["total"]

    lebar = 40
    waktu = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\n" + "=" * lebar)
    print("STRUK PEMBELIAN".center(lebar))
    print(f"\nWaktu: {waktu}")
    print(f"Kasir: {username}")
    print(f"Tipe: {tipe_pesanan}")
    if tipe == "1":
        print(f"No. Meja: {no_meja}")
    print("=" * lebar)
    for p in pesanan:
        print(p["menu"])
        print(f"{p['jumlah']} x Rp.{p['harga']} = Rp.{p['subtotal']}")
    print("-" * lebar)
    print(f"Total Pesanan: Rp.{total_belanja}")
    if persen_dsikon > 0:
        print(f"Diskon 5% : Rp.{total_diskon}")
    else:
        print("Diskon: -")
    print(f"TOTAL AKHIR: Rp.{total_akhir}")
    print("-" * lebar)
    print("Terimakasih".center(lebar))
    print("Selamat Menikmati...:)".center(lebar))

    data_pesanan =[]
    for p in pesanan:
        data_pesanan.append({
            "tanggal": waktu,
            "kasir": username,
            "tipe": tipe_pesanan,
            "no meja": no_meja,
            "menu": p["menu"],
            "jumlah": p["jumlah"],
            "harga": p["harga"],
            "subtotal": p["subtotal"],
            "diskon": p["diskon"],
            "total": p["total"],
            "keterangan": status_member,
        })
    pd.DataFrame(data_pesanan).to_csv(
        "penjualan.csv",
        mode="a",
        header=not os.path.exists("penjualan.csv"),
        index=False,
    )
    menu.to_csv("menu.csv", index=False)

    input("\nTekan Enter untuk kembali ke menu...")

# ---------- 3. Rekap Penjualan ----------

def rekap_penjualan():
    os.system('cls')
    tampilan_awal()
    print("REKAP PENJUALAN HARI INI".center(55))

    try:
        df = pd.read_csv("penjualan.csv")
    except FileNotFoundError:
        print("\nBelum ada data penjualan.")
        input("\nTekan Enter untuk kembali...")
        return
    df["tanggal"] = pd.to_datetime(df["tanggal"])
    hari_ini = pd.Timestamp.today().normalize()
    hasil = df[df["tanggal"].dt.normalize() == hari_ini]
    if hasil.empty:
        print("\nBelum ada penjualan hari ini.")
    else:
        print()
        print(tabulate(hasil, headers="keys", tablefmt="fancy_grid", showindex=False))
        print(f"\nTotal sebelum diskon : {hasil['subtotal'].sum()}")
        print(f"Total diskon         : {hasil['diskon'].sum()}")
        print(f"Total pendapatan     : {hasil['total'].sum()}")
 
    input("\nTekan Enter untuk kembali ke menu...")

# ---------- 4. Kelola Member ----------

def lihat_member():
    os.system('cls')
    tampilan_awal()
    print("Daftar Member")
    member = pd.read_csv("member.csv", dtype=str)
    if len(member) == 0:
        print("Belum Ada Member")
    else:
        tampil_member = member.copy()
        tampil_member.index += 1
        print(tabulate(tampil_member, headers="keys",
                       tablefmt="fancy_grid", disable_numparse=True))
    input("\nTekan Enter untuk Kembali")

def tambah_member():
    os.system('cls')
    tampilan_awal()
    print("Tambah Akun Member".center(55))
    member = pd.read_csv("member.csv", dtype=str)
    while True:
        nama = input("Masukkan Nama: ").strip()
        if not nama.isalpha():
            print("Nama hanya boleh berisi huruf")
            continue
        break
    while True:
        nomor = input("Masukkan Nomor Telepon: ").strip()
        if not nomor.isdigit():
            print("Nomor Telpon harus berupa angka!")
            continue
        elif len(nomor) < 10 or len(nomor) > 12:
            print("Nomor Telpon harus 10 sampai 12 digit")
            continue
        elif nomor in member["nomor telpon"].values:
            print("Nomor Telpon sudah terdaftar")
            continue
        break

    data_baru = pd.DataFrame([{"nama": nama, "nomor telepon": nomor}])
    data_baru.to_csv("member.csv", mode="a", header=False, index=False)
    print("Member berhasil ditambahkan!")
    input("Tekan enter untuk kembali...")

def hapus_member():
    os.system('cls')
    tampilan_awal()
    print("Hapus Akun Member".center(55))
    member = pd.read_csv("member.csv", dtype=str)
    if len(member) == 0:
        print("Belum ada member")
        input("Tekan enter untuk kembali...")
        return
    tampil_member = member.copy()
    tampil_member.index += 1
    print(tabulate(tampil_member, headers="keys",
                   tablefmt="fancy_grid", disable_numparse=True))

    while True:
        pilih = input("Pilih No. Member yang ingin dihapus (0 untuk batal): ").strip()
        if not pilih.isdigit():
            print("Input harus berupa angka!")
            continue
        pilih = int(pilih)
        if pilih == 0:
            break
        elif pilih > len(member):
            print("Member tidak ditemukan")
            continue

        idx = pilih - 1
        while True:
            yakin = input(f"Yakin hapus {member.at[idx, 'nama']}? (y/t)").lower().strip()
            if yakin == "y" or yakin == "t":
                break
            else:
                print("Input harus berupa y atau t")
                continue
        if yakin == "y":
            data =[]
            for i in range(len(member)):
                if i != idx:
                    data.append({
                        "Nama": member.at[i, "nama"],
                        "Nomor": member.at[i, "nomor telpon"],
                    })
            member = pd.DataFrame(data, columns=["nama", "nomor telpon"])
            member.to_csv("member.csv", index=False)
            print("Member berhasil dihapus!")
        else:
            print("Hapus Member dibatalkan")
        break
    input("Tekan enter untuk kembali...")

def ubah_member():
    os.system('cls')
    tampilan_awal()
    print("Ubah Akun Member".center(55))
    member = pd.read_csv("member.csv", dtype=str)
    if len(member) == 0:
        print("Belum Ada Member")
        input("Tekan enter untuk kembali...")
        return

    tampil = member.copy()
    tampil.index += 1
    print(tabulate(tampil, headers="keys",
                   tablefmt="fancy_grid", disable_numparse=True))

    while True:
        pilih = input("Pilih No Member yang ingin diubah (0 untuk batal): ").strip()
        if not pilih.isdigit():
            print("Input harus berupa angka!")
            continue
        pilih = int(pilih)
        if pilih == 0:
            break
        elif pilih > len(member):
            print("Member tidak ditemukan")
            continue

        idx = pilih - 1
        while True:
            nama_baru = input("Masukkan Nama Baru: ").strip()
            if not nama_baru.isalpha():
                continue
            break
        while True:
            nomor_baru = input("Masukkan Nomor Telpon Baru: ").strip()
            if not nomor_baru.isdigit():
                print("Nomor Telpon harus berupa angka!")
                continue
            elif len(nomor_baru) < 10 or len(nomor_baru) > 12:
                print("Nomor Telpon harus 10 sampai 13 digit!")
                continue
            dipakai = False
            for i in range(len(member)):
                if i != idx and member.at[i, "nomor telpon"] == nomor_baru:
                    dipakai = True
                    continue
            if dipakai:
                print("Nomor Telpon sudah dipakai")
                continue
            break
        member.at[idx, "nama"] = nama_baru
        member.at[idx, "nomor telpon"] = nomor_baru
        member.to_csv("member.csv", index=False)
        print("Data member berhasil diubah")
        break
    input("\nTekan enter untuk kembali...")

def kelola_member():
    while True:
        os.system('cls')
        tampilan_awal()
        print("MENU KELOLA MEMBER".center(55))
        print("1. Lihat Daftar Member")
        print("2. Tambah Akun Member")
        print("3. Hapus Akun Member")
        print("4. Ubah Akun Member")
        print("5. Kembali")
        pilihan = input("Pilih Menu (1/2/3/4/5): ").strip()
        if pilihan == "1":
            lihat_member()
        elif pilihan =="2":
            tambah_member()
        elif pilihan == "3":
            hapus_member()
        elif pilihan == "4":
            ubah_member()
        elif pilihan == "5":
            break
        else:
            print("Pilihan Tidak Valid")
            input("Enter untuk melanjutkan...")

# ---------- Menu Utama Kasir ----------

def menu_kasir(username):
    while True:
        os.system('cls')
        tampilan_awal()
        print("MENU UTAMA KASIR".center(55))
        print("1. Profil")
        print("2. Transaksi")
        print("3. Rekap Penjualan")
        print("4. Kelola Member")
        print("5. Logout")

        pilihan = input("Pilih Menu (1/2/3/4/5): ")

        if pilihan == "1":
            profil(username) 
        elif pilihan == "2":
            transaksi(username)
        elif pilihan == "3":
            rekap_penjualan()
        elif pilihan == "4":
            kelola_member()
        elif pilihan == "5":
            os.system('cls')
            tampilan_awal()
            print("Logout Berhasil")
            input("Tekan Enter untuk Login Kembali...")
            login()
            return
        else:
            os.system('cls')
            print("Menu Tidak Tersedia")
            input("Enter untuk melanjutkan...")

login()
