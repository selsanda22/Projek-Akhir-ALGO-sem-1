import csv
import pandas as pd
from tabulate import tabulate
import os
from datetime import date, timedelta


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

JENDELA_HARI = 7     # maksimal berapa hari ke belakang yang dihitung
BUFFER_PERSEN = 10   # cadangan 10% di atas rata-rata


def baca_penjualan():
    """penjualan.csv -> {(nama menu huruf kecil, tanggal): total jumlah}"""
    hasil = {}
    try:
        with open("penjualan.csv", "r") as f:
            for row in csv.DictReader(f):
                bagian = row["Tanggal"][:10].split("-")
                tgl = date(int(bagian[0]), int(bagian[1]), int(bagian[2]))
                kunci = (row["Menu"].lower(), tgl)
                hasil[kunci] = hasil.get(kunci, 0) + int(row["Jumlah"])
    except FileNotFoundError:
        print("File penjualan.csv belum ada, belum ada data penjualan.")
    return hasil


def hitung_saran(m, penjualan, hari_ini):
    """Return (saran, keterangan) untuk satu menu.
    Rata-rata penjualan maksimal 7 hari terakhir (sampai kemarin) + 10%."""
    nama = m["nama"].lower()
    kemarin = hari_ini - timedelta(days=1)

    # cari tanggal pertama menu ini terjual
    tanggal_jual = []
    for kunci in penjualan:
        if kunci[0] == nama:
            tanggal_jual.append(kunci[1])
    if len(tanggal_jual) == 0:
        return stok_awal, "belum ada penjualan, pakai stok awal"

    # mulai hitung dari tanggal pertama terjual, tapi maksimal 7 hari ke belakang
    awal = min(tanggal_jual)
    batas = kemarin - timedelta(days=JENDELA_HARI - 1)
    if awal < batas:
        awal = batas

    pembagi = (kemarin - awal).days + 1   # jumlah hari yang dihitung
    if pembagi <= 0:
        return stok_awal, "baru terjual hari ini, pakai stok awal"

    total = 0
    for i in range(pembagi):
        total += penjualan.get((nama, awal + timedelta(days=i)), 0)

    # saran = rata-rata + buffer, dibulatkan ke atas (pakai // dan % saja)
    atas = total * (100 + BUFFER_PERSEN)
    bawah = pembagi * 100
    saran = atas // bawah
    if atas % bawah != 0:
        saran += 1

    ket = f"rata-rata {round(total / pembagi, 1)}/hari dari {pembagi} hari"
    if pembagi < JENDELA_HARI:
        ket += " (perkiraan kasar)"
    if total == 0:
        ket += ", tidak laku"
    return saran, ket


def saran_stok():
    tampilan_awal()
    print("SARAN STOK BESOK".center(55))
    menu = baca_menu()
    if len(menu) == 0:
        print("\nBelum ada menu.")
        return
    penjualan = baca_penjualan()
    hari_ini = date.today()
    berubah = False

    for m in menu:
        saran, ket = hitung_saran(m, penjualan, hari_ini)
        selisih = saran - m["stok"]
        if selisih > 0:
            tanda = "+" + str(selisih)
        else:
            tanda = str(selisih)
        print(f"\n{m['nama']}: stok {m['stok']}, saran {saran} ({tanda})")
        print(f"  [{ket}]")
        if selisih == 0:
            continue
        while True:
            jawab = input("  Terapkan? (y/n): ").strip().lower()
            if jawab == "y" or jawab == "n":
                break
            print("  Input harus y/n!")
        if jawab == "y":
            m["stok"] = saran
            berubah = True

    if berubah:
        simpan_menu(menu)
        print("\nStok berhasil diperbarui.")
    else:
        print("\nTidak ada perubahan stok.")


def kelola_stok():
    while True:
        tampilan_awal()
        print("KETERSEDIAAN STOK".center(55))
        menu = baca_menu()
        print(tabulate([[i + 1, m["nama"], m["stok"]] for i, m in enumerate(menu)],
                       headers=["No", "Menu", "Stok"], tablefmt="grid"))
        print("\n1. Tambah Stok\n2. Kurangi Stok\n3. Saran Stok Besok\n4. Kembali")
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
            saran_stok()
        elif pilih == "4":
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
                menu.append({"nama": nama, "harga": harga, "stok": stok_awal})
                simpan_menu(menu)
                print(f"Menu ditambah dengan stok awal {stok_awal}.")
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
        stok = int(menu.at[idx, "Stok"])
        if stok == 0:
            print("Menu Telah Habis")
            continue
        if jumlah > stok:
            print(f"Stok kurang, saat ini hanya tersisa {stok} porsi")
            continue

        menu.at[idx, "Stok"] = stok - jumlah
        harga = menu.at[idx, "Harga"]

        pesanan.append({
            "menu" : menu.at[idx, "Menu"],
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
        if no_telp in data_member["Nomor Telpon"]:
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
            "Tanggal": waktu,
            "Kasir": username,
            "Tipe": tipe_pesanan,
            "No Meja": no_meja,
            "Menu": p["menu"],
            "Jumlah": p["jumlah"],
            "Harga": p["harga"],
            "Subtotal": p["subtotal"],
            "Diskon": p["diskon"],
            "Total": p["total"],
            "Keterangan": status_member,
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
        print(tabulate(tampil_member, headers="keys", tablefmt="fancy_grid"))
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
        if len(nomor) < 10 or len(nomor) > 12:
            print("Nomor Telpon harus 10 sampai 12 digit")
            continue
        if nomor in member["Nomor Telpon"].values:
            print("Nomor Telpon sudah terdaftar")
            continue
        break

    data_baru = pd.DataFrame([{"Nama": nama, "Nomor Telepon": nomor}])
    data_baru.to_csv("member.csv", mode="a", header=False, index=False)
    print("Member berhasil ditambahkan!")
    input("Tekan enter untuk kembali...")

def hapus_member():
    os.system('cls')
    tampilan_awal()
    print("Hapus Akun Member".center(55))
    member = pd.read_csv("member.csv", dtype=str)
    if len(member) == 0:
        print("Blum ada member")
        input("Tekan enter untuk kembali...")
        return
    tampil_member = member.copy()
    tampil_member.index += 1
    print(tabulate(tampil_member, headers="keys", tablefmt="fancy_grid"))

    while True:
        pilih = input("Pilih No. Member yang ingin dihapus (0 untuk batal): ").strip()
        if not pilih.isdigit():
            print("Input harus berupa angka!")
            continue
        pilih = int(pilih)
        if pilih == 0:
            break
        if pilih > len(member):
            print("Member tidak ditemukan")
            continue

        idx = pilih - 1
        while True:
            yakin = input(f"Yakin hapus {member.at[idx, 'Nama']}? (y/t)").lower().strip()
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
                        "Nama": member.at[i, "Nama"],
                        "Nomor": member.at[i, "Nomor Telpon"],
                    })
            member = pd.DataFrame(data, columns=["Nama", "Nomor Telpon"])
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
    print(tabulate(tampil, headers="keys", tablefmt="fancy_grid"))

    while True:
        pilih = input("Pilih No Member yang ingin diubah (0 untuk batal): ").strip()
        if not pilih.isdigit():
            print("Input harus berupa angka!")
            continue
        pilih = int(pilih)
        if pilih == 0:
            break
        if pilih > len(member):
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
            if len(nomor_baru) < 10 or len(nomor_baru) > 12:
                print("Nomor Telpon harus 10 sampai 13 digit!")
                continue
            dipakai = False
            for i in range(len(member)):
                if i != idx and member.at[i, "Nomor Telpon"] == nomor_baru:
                    dipakai = True
                    continue
            if dipakai:
                print("Nomor Telpon sudah dipakai")
                continue
            break
        member.at[idx, "Nama"] = nama_baru
        member.at[idx, "Nomor Telpon"] = nomor_baru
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
