import csv
import pandas as pd
from tabulate import tabulate
import os


# isdigit() #angka
# isalpha() #huruf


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
    os.system('cls' if os.name == 'nt' else 'clear')
    lebar = 65
    logo = [
        "╔═════════════════════════════════════════════════════════════╗",
        "║                                                             ║",
        "║     ██╗  ██╗ █████╗  ██████╗██╗  ██╗██╗███╗   ██╗ ██████╗     ║",
        "║     ██║ ██╔╝██╔══██╗██╔════╝██║  ██║██║████╗  ██║██╔════╝     ║",
        "║     █████╔╝ ███████║██║     ███████║██║██╔██╗ ██║██║  ███╗    ║",
        "║     ██╔═██╗ ██╔══██║██║     ██╔══██║██║██║╚██╗██║██║   ██║    ║",
        "║     ██║  ██╗██║  ██║╚██████╗██║  ██║██║██║ ╚████║╚██████╔╝    ║",
        "║     ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝     ║",
        "║                                                             ║",
        "║                                                              ║",
        "╚═════════════════════════════════════════════════════════════╝"
    ]
    for baris in logo:
        print(baris.center(lebar))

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
        print("\n1. Kelola Akun Kasir")
        print("2. Laporan Keuangan")
        print("3. Ketersediaan Stok")
        print("4. Kelola Menu")
        print("5. Logout")
        pilih = input("\nPilih menu: ")

        if pilih == "1":
            kelola_kasir()
        elif pilih == "2":
            laporan_keuangan()
        elif pilih == "3":
            kelola_stok()
        elif pilih == "4":
            kelola_menu()
        elif pilih == "5":
            print("Logout berhasil.")
            input("Enter untuk kembali ke login...")
            login()      
            return
        else:
            print("Pilihan tidak valid!")
            input("Enter untuk melanjutkan...")

STOK_AWAL = 50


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
        pass
    return menu


def simpan_menu(menu):
    with open("menu.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nama", "harga", "stok"])
        for m in menu:
            w.writerow([m["nama"], m["harga"], m["stok"]])


def baca_transaksi():
    """transaksi.csv: tanggal,menu,jumlah,total  (tanggal format YYYY-MM-DD)"""
    data = []
    try:
        with open("transaksi.csv", "r") as f:
            r = csv.reader(f)
            next(r)
            for row in r:
                data.append({
                    "tanggal": row[0],
                    "menu": row[1],
                    "jumlah": int(row[2]),
                    "total": int(row[3]),
                })
    except FileNotFoundError:
        pass
    return data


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


# ---------- 1. Kelola Akun Kasir ----------

def kelola_kasir():
    while True:
        tampilan_awal()
        print("KELOLA AKUN KASIR".center(55))
        user = baca_user()
        kasir = [u for u in user if u["role"] == "kasir"]
        print(tabulate([[i + 1, k["username"], k["password"]] for i, k in enumerate(kasir)],
                       headers=["No", "Username", "Password"], tablefmt="grid"))
        print("\n1. Tambah Kasir\n2. Ubah Kasir\n3. Hapus Kasir\n4. Kembali")
        pilih = input("Pilih: ")

        if pilih == "1":
            usn = input("Username baru: ")
            if any(u["username"] == usn for u in user):
                print("Username sudah dipakai!")
            elif usn == "":
                print("Username tidak boleh kosong!")
            else:
                pw = input("Password baru: ")
                user.append({"username": usn, "password": pw, "role": "kasir"})
                simpan_user(user)
                print("Kasir berhasil ditambah.")
        elif pilih in ("2", "3"):
            usn = input("Username kasir: ")
            target = next((u for u in user if u["username"] == usn and u["role"] == "kasir"), None)
            if target is None:
                print("Kasir tidak ditemukan!")
            elif pilih == "2":
                pw = input("Password baru: ")
                target["password"] = pw
                simpan_user(user)
                print("Password berhasil diubah.")
            else:
                user.remove(target)
                simpan_user(user)
                print("Kasir berhasil dihapus.")
        elif pilih == "4":
            return
        else:
            print("Pilihan tidak valid!")
        input("Enter untuk melanjutkan...")


# ---------- 2. Laporan Keuangan ----------

def laporan_keuangan():
    tampilan_awal()
    print("LAPORAN KEUANGAN".center(55))
    awal = input_tanggal("Tanggal awal  (YYYY-MM-DD): ")
    akhir = input_tanggal("Tanggal akhir (YYYY-MM-DD): ")
    if awal > akhir:
        print("Tanggal awal tidak boleh lebih besar dari tanggal akhir!")
        input("Enter untuk kembali...")
        return

    data = [t for t in baca_transaksi() if awal <= t["tanggal"] <= akhir]

    if not data:
        print("\nTidak ada transaksi pada periode tersebut.")
    else:
        print(tabulate([[t["tanggal"], t["menu"], t["jumlah"], t["total"]] for t in data],
                       headers=["Tanggal", "Menu", "Jumlah", "Total"], tablefmt="grid"))
        print(f"\nTotal Transaksi : {len(data)}")
        print(f"Total Omzet     : Rp{sum(t['total'] for t in data):,}")
    input("\nEnter untuk kembali...")


# ---------- 3. Ketersediaan Stok ----------

def kelola_stok():
    while True:
        tampilan_awal()
        print("KETERSEDIAAN STOK".center(55))
        menu = baca_menu()
        print(tabulate([[i + 1, m["nama"], m["stok"]] for i, m in enumerate(menu)],
                       headers=["No", "Menu", "Stok"], tablefmt="grid"))
        print("\n1. Tambah Stok\n2. Kurangi Stok\n3. Kembali")
        pilih = input("Pilih: ")

        if pilih in ("1", "2"):
            nama = input("Nama menu: ")
            target = next((m for m in menu if m["nama"].lower() == nama.lower()), None)
            if target is None:
                print("Menu tidak ditemukan!")
            else:
                jumlah = input_angka("Jumlah: ")
                if jumlah <= 0:
                    print("Jumlah harus lebih dari 0!")
                elif pilih == "1":
                    target["stok"] += jumlah
                    simpan_menu(menu)
                    print("Stok berhasil ditambah.")
                elif jumlah > target["stok"]:
                    print("Stok tidak cukup untuk dikurangi!")
                else:
                    target["stok"] -= jumlah
                    simpan_menu(menu)
                    print("Stok berhasil dikurangi.")
        elif pilih == "3":
            return
        else:
            print("Pilihan tidak valid!")
        input("Enter untuk melanjutkan...")


# ---------- 4. Kelola Menu ----------

def kelola_menu():
    while True:
        tampilan_awal()
        print("KELOLA MENU".center(55))
        menu = baca_menu()
        print(tabulate([[i + 1, m["nama"], m["harga"], m["stok"]] for i, m in enumerate(menu)],
                       headers=["No", "Menu", "Harga", "Stok"], tablefmt="grid"))
        print("\n1. Tambah Menu\n2. Hapus Menu\n3. Kembali")
        pilih = input("Pilih: ")

        if pilih == "1":
            nama = input("Nama menu: ")
            if nama == "":
                print("Nama tidak boleh kosong!")
            elif any(m["nama"].lower() == nama.lower() for m in menu):
                print("Menu sudah ada!")
            else:
                harga = input_angka("Harga: ")
                menu.append({"nama": nama, "harga": harga, "stok": STOK_AWAL})
                simpan_menu(menu)
                print(f"Menu ditambah dengan stok awal {STOK_AWAL}.")
        elif pilih == "2":
            nama = input("Nama menu yang dihapus: ")
            target = next((m for m in menu if m["nama"].lower() == nama.lower()), None)
            if target is None:
                print("Menu tidak ditemukan!")
            else:
                menu.remove(target)
                simpan_menu(menu)
                print("Menu berhasil dihapus.")
        elif pilih == "3":
            return
        else:
            print("Pilihan tidak valid!")
        input("Enter untuk melanjutkan...")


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
        if pw == pw_lama:
            print("Password benar!")
            break
        print("Password Lama Salah")
    
    while True:
            pw_baru = input("Masukkan Password Baru: ")
            if pw_baru.strip() == "":
                print("Pasword tidak boleh kosong atau spasi")
                continue
            if pw_baru == pw_lama:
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

def transaksi():
    os.system('cls')
    tampilan_awal()
    print("TRANSAKSI".center(55))
    menu = pd.read_csv("menu.csv")
    penjualan = pd.read_csv("penjualan.csv")

    tampilkan_menu = menu.copy()
    tampilkan_menu.index += 1
    print("\nDaftar Menu Kafe Kaching:")
    print(tabulate(tampilkan_menu, tablefmt='fancy_grid'))


    while True:
        try:
            jumlah_jenis = int(input("Masukkan Jumlah Jenis Menu yang ingin Dipesan: "))
        except ValueError:
            print("Input harus berupa angka!")
        if jumlah_jenis <= 0:
            print("Pesanan minimal 1 jenis menu !!")
            input("Enter untuk melanjutkan...")
            continue 
        elif jumlah_jenis > len(menu):
            print("Jenis menu kami tidak sebanyak itu")
            input("Enter untuk melanjutkan...")
        break
        
    pesanan = []

    for i in range(jumlah_jenis):
        print(f"\nOrderan Menu ke-{i+1}")
        while True:
            try:
                nomor_menu = int(input("Masukkan Nomor Menu: "))
                if nomor_menu < 0 or nomor_menu > len(menu):
                    print("Nomor menu tidak tersedia")
                    continue

                jumlah = int(input("Masukkan jumlah pesanan: "))
                if jumlah <= 0:
                        print("Jumlah pesanan minimal 1 porsi")
                        continue
            except ValueError:
                print("Input harus berupa angka!")
                continue
                
            idx = nomor_menu - 1

            stok = int(menu.at[idx, "Stok"])
            if stok == 0:
                print("Menu ini telah habis")
                continue
            if jumlah > stok:
                print(f"Stok kurang, saat ini hanya tersisa {stok}")
                continue

            menu.at[idx, "Stok"] = stok - jumlah
            harga = int(menu.at[idx, "Harga"])
            pesanan.append({
                "menu": menu.at[idx, "Menu"],
                "jumlah": jumlah,
                "harga": harga,
                "subtotal": harga * jumlah,
            })
            break

    total_belanja = 0
    for p in pesanan:
        total_belanja += p["subtotal"]
        
    if total_belanja >= 150000:
        persen_diskon = 0.05
    else:
        persen_diskon = 0
        
    total_diskon = 0
    total_akhir = 0
    for p in pesanan:
        p["diskon"] = round(p["subtotal"] * persen_diskon)
        p["total"] = p["subtotal"] - p["diskon"]
        total_diskon += p["diskon"]
        total_akhir += p["total"]

    lebar = 40
    waktu = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    diskon = 0.05
    print("\n" + "=" * 40)
    print("STRUK PEMBELIAN".center(lebar))
    print(f"Waktu : {waktu}")
    print("=" * 40)
    for i in pesanan:
        print(i["menu"])
        print(f"{i['jumlah']} x Rp.{i['harga']} = Rp{i['subtotal']}")
    print("-" * 40)
    print(f"Total Belanja: Rp.{total_belanja}")
    if persen_diskon == diskon:
        print(f"Diskon 5% : Rp.{total_diskon}")
    else:
        print("Diskon : -")
    print(f"TOTAL AKHIR : Rp.{total_akhir}")
    print("-" * 40)
    print("Terimakasih".center(lebar))
    print("Selamat Menikmati.. :)".center(lebar))

    data_pesanan = []
    for p in pesanan:
        data_pesanan.append({
            "Tanggal": waktu,
            "Menu": p["menu"],
            "Jumlah": p["jumlah"],
            "Harga": p["harga"],
            "Subtotal": p["subtotal"],
            "Diskon": p["diskon"],
            "Total": p["total"],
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
    df["Tanggal"] = pd.to_datetime(df["Tanggal"])
    hari_ini = pd.Timestamp.today().normalize()
    hasil = df[df["Tanggal"].dt.normalize() == hari_ini]
    if hasil.empty:
        print("\nBelum ada penjualan hari ini.")
    else:
        print()
        print(tabulate(hasil, headers="keys", tablefmt="fancy_grid", showindex=False))
        print(f"\nTotal sebelum diskon : {hasil['Subtotal'].sum()}")
        print(f"Total diskon         : {hasil['Diskon'].sum()}")
        print(f"Total pendapatan     : {hasil['Total'].sum()}")
 
    input("\nTekan Enter untuk kembali ke menu...")
    menu_kasir()

# ---------- 4. Kelola Member ----------

def kelola_member():
    pass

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
            profil(username) #udh dibenerin
        elif pilihan == "2":
            transaksi()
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
