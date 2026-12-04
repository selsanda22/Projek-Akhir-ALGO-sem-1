# =====================================================================
# KACHING - Program Kasir Kafe (versi disesuaikan dengan materi Sem 1)
#
# CARA BACA PENANDA (tekan Ctrl+F lalu cari kata "DIUBAH" / "BARU"):
#   [DIUBAH-A]  modul csv, readlines(), split(), mode="a" di to_csv
#               -> pandas read_csv / to_csv / concat (materi File & Data Handling)
#   [DIUBAH-B]  tabulate TETAP dipakai, tapi pemanggilannya dirapikan lewat tampilkan_tabel()
#               (nomor urut kolom "No", tanpa .copy() dan index += 1)
#   [DIUBAH-C]  os.path.exists dihapus (os.system('cls') tetap dipakai)
#   [DIUBAH-D]  datetime/timedelta/to_datetime/strftime/.dt
#               -> slicing string [:10] + list
#   [DIUBAH-F]  is None / is not / for-else / default None / round() /
#               format :, :+d :.1f -> ==, flag, //, %, ternary
#   [DIUBAH-G]  dict.get(), key tuple, max/min, set(), list.index(),
#               .values, .tolist(), .copy(), .empty -> loop, list(), len()
#   [DIPERTAHANKAN] 2 hal yang tidak ada di materi dan tidak ada penggantinya
#               (pd.Timestamp.now() dan dtype=str), lihat penjelasan di kodenya
# =====================================================================

# [DIUBAH-A][DIUBAH-D]
# import csv dan datetime dihapus (diganti pandas). os dan tabulate tetap dipakai.
import os
import pandas as pd
from tabulate import tabulate


# ---------- Fungsi bantu tampilan & teks ----------

def cetak_tabel(df, daftar_no):
    # [BARU-B] pembungkus tabulate. daftar_no = isi kolom "No" untuk tiap baris
    # (showindex=... memakai list nomor itu sebagai kolom paling kiri)
    print(tabulate(df, headers=["No"] + list(df.columns), tablefmt="fancy_grid",
                   showindex=daftar_no, disable_numparse=True))

def tampilkan_tabel(df):
    # [BARU-B] nomor urut 1, 2, 3, ... (list(range(...)) = materi Sequential)
    cetak_tabel(df, list(range(1, len(df) + 1)))

def tampilkan_menu(menu):
    # [BARU-B] dipakai di banyak tempat (dulu tabulate ditulis berulang-ulang)
    tabel = pd.DataFrame([[m["nama"], m["harga"], m["stok"]] for m in menu],
                         columns=["Menu", "Harga", "Stok"])
    tampilkan_tabel(tabel)

def waktu_sekarang():
    # [DIPERTAHANKAN] Materi tidak membahas cara ambil jam/tanggal sama sekali,
    # padahal struk & rekap harian butuh waktu transaksi. Dipakai pandas
    # (yang sudah ada di materi) dan HANYA di fungsi ini.
    # Hasil: "2026-12-03 11:01:23" (str() + slicing [:19] = materi)
    return str(pd.Timestamp.now())[:19]


# ---------- Baca / tulis file user ----------

def baca_user():
    user = []
    try:
        # [DIUBAH-A] dulu: open + readlines() + split(",")
        # [DIPERTAHANKAN] dtype=str supaya password angka seperti "0123" tidak kehilangan angka 0
        df = pd.read_csv("user.csv", dtype=str)
        for i in range(len(df)):
            user.append({"username": df.at[i, "username"],
                         "password": df.at[i, "password"],
                         "role": df.at[i, "role"],
                         "wajib_ganti": df.at[i, "wajib_ganti"]})
    except FileNotFoundError:
        print("File user.csv tidak ditemukan")
    return user

def simpan_user(user):
    # [DIUBAH-A] dulu: csv.writer
    df = pd.DataFrame(user, columns=["username", "password", "role", "wajib_ganti"])
    df.to_csv("user.csv", index=False)

def tampilan_awal():
    os.system('cls')
    lebar = 55
    print("🛒 ================================================= 🛒".center(lebar))
    print("KACHING".center(lebar))
    print("🛒 ================================================= 🛒".center(lebar))

def login():
    while True:
        user = baca_user()
        if not user:
            return
        tampilan_awal()
        print("LOGIN".center(55))
        username = input("\nMasukkan Username Anda: ")
        password = input("Masukkan Password Anda: ")
        ditemukan = False   # [DIUBAH-F] dulu for-else, sekarang pakai variabel penanda
        for i in user:
            if i["username"] == username and i["password"] == password:
                ditemukan = True
                print(f"Login Berhasil, Selamat Datang {i['username']}")
                input("Enter untuk melanjutkan...")
                if i["role"] == "owner":
                    menu_owner()
                else:
                    ganti_password_pertama(username)
                    menu_kasir(username)
                break
        if not ditemukan:
            print("Username atau Password Salah")
            input("Tekan Enter untuk coba lagi...")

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
            kelola_kasir()
        elif pilih == "3":
            kelola_stok()
        elif pilih == "4":
            kelola_menu()
        elif pilih == "5":
            rekap_penjualan_owner()
        elif pilih == "6":
            print("Logout berhasil.")
            input("Enter untuk kembali ke login...")
            return
        else:
            print("Pilihan tidak valid!")
            input("Enter untuk melanjutkan...")

stok_awal = 50

# ---------- Fungsi bantu (baca/tulis file) ----------

def baca_menu():
    menu = []
    try:
        # [DIUBAH-A] dulu: open + readlines() + split(",")
        df = pd.read_csv("menu.csv")
        for i in range(len(df)):
            menu.append({"nama": df.at[i, "nama"],
                         "harga": int(df.at[i, "harga"]),
                         "stok": int(df.at[i, "stok"])})
    except FileNotFoundError:
        print("File menu.csv tidak ditemukan")
    return menu

def simpan_menu(menu):
    # [DIUBAH-A] dulu: csv.writer
    df = pd.DataFrame(menu, columns=["nama", "harga", "stok"])
    df.to_csv("menu.csv", index=False)

def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input harus berupa angka!")

def konfirmasi (pesan):
    while True:
        jawab = input(f"{pesan} (y/t): ").strip().lower()
        if jawab == "y":
            return True
        elif jawab == "t":
            return False
        else:
            print("Input harus berupa y atau t!")

def pilih_nomor(pesan, maks, pesan_lebih="Data tidak ditemukan"):
    # [DIUBAH-F] maks=None dihapus (semua pemanggilan selalu mengisi maks),
    #            jadi tidak perlu cek "is not None"
    while True:
        pilih = input(pesan).strip()
        if not pilih.isdigit():
            print("Input harus berupa angka!")
        elif int(pilih) > maks:
            print(pesan_lebih)
        else:
            return int(pilih)

def baca_member():
    try:
        # [DIPERTAHANKAN] dtype=str supaya nomor telpon "08123..." tidak kehilangan angka 0 di depan
        return pd.read_csv("member.csv", dtype=str)
    except FileNotFoundError:
        # [DIUBAH-A] dulu ada pd.errors.EmptyDataError; pola ini sama dengan contoh CRUD di materi
        kosong = pd.DataFrame({"nama": [], "nomor telpon": []})
        kosong.to_csv("member.csv", index=False)
        return kosong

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

    if akun == None:   # [DIUBAH-F] dulu "is None"
        print("\nData owner tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return

    print(f"\nUsername: {akun['username']}")
    print(f"Role    : {akun['role']}")
    print(f"Password: {'*' * len(akun['password'])}")

    lihat = konfirmasi("Lihat Password?")
    if lihat == True:
        print(f"\nPassword: {akun['password']}")
    input("\nTekan Enter untuk kembali...")

def ubah_username_owner():
    user = baca_user()
    akun = cari_owner(user)
    tampilan_awal()
    print("UBAH USERNAME OWNER".center(55))

    if akun == None:   # [DIUBAH-F] dulu "is None"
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
        elif username_baru == "":
            print("Username tidak boleh kosong!")
            continue
        elif username_baru == akun["username"]:
            print("Username baru tidak boleh sama dengan yang lama")
            continue
        elif "," in username_baru or '"' in username_baru:
            print("Tidak boleh memakai koma atau tanda kutip!")
            continue

        dipakai = False
        for u in user:
            # [DIUBAH-F] dulu "u is not akun and ..."; tidak perlu lagi karena
            # username milik akun sendiri sudah ditolak di atas
            if u["username"] == username_baru:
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

    if akun == None:   # [DIUBAH-F] dulu "is None"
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
        elif pw_baru == "":
            print("Password tidak boleh kosong atau spasi")
            continue
        elif pw_baru == pw_lama:
            print("Password baru tidak boleh sama dengan password lama")
            continue
        elif "," in pw_baru or '"' in pw_baru:
            print("Tidak boleh memakai koma atau tanda kutip!")
        else:
            break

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
        print("4. Kembali")
        pilih = input("\nPilih Menu (1-4): ")
        if pilih == "1":
            lihat_kasir()
        elif pilih == "2":
            tambah_kasir()
        elif pilih == "3":
            hapus_kasir()
        elif pilih == "4":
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
            data_kasir.append([u["username"], u["role"], u["wajib_ganti"]])
    if data_kasir:
     
        tampilkan_tabel(pd.DataFrame(data_kasir, columns=["Username", "Role", "Wajib Ganti Password"]))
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
        elif username == "0":
            return
        elif "," in username or '"' in username:
            print("Tidak boleh memakai koma atau tanda kutip!")
            continue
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
        elif "," in password or '"' in password:
            print("Password tidak boleh memakai koma!")
            continue
        else:
            break
    user.append({"username": username, "password": password, "role": "kasir", "wajib_ganti": "ya"})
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
     
        tampilkan_tabel(pd.DataFrame(data_kasir, columns=["Username", "Role"]))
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
    tampilan_awal()
    print("Tambah Stok".center(55))
    menu = baca_menu()
    tampilkan_menu(menu)
    pilih = pilih_nomor("\nMasukkan No. Menu (0 untuk kembali): ", len(menu), "Menu Tidak Ditemukan")
    if pilih == 0:
        return

    target = menu[int(pilih) - 1]
    print(f"Menu dipilih: {target['nama']} (stok sekarang {target['stok']})")

    while True:
        jumlah = input("Jumlah (0 untuk kembali): ").strip()
        if jumlah == "0":
            return
        elif not jumlah.isdigit():
            print("Input harus berupa angka!")
        else:
            break

    target["stok"] = int(target["stok"]) + int(jumlah)
    simpan_menu(menu)
    print("Stok berhasil ditambah.")
    input("Tekan Enter untuk kembali...")

# ---------- 2. Kurangi Stok ----------

def kurangi_stok():
    tampilan_awal()
    print("Kurangi Stok".center(55))
    menu = baca_menu()
    tampilkan_menu(menu)
    pilih = pilih_nomor("\nMasukkan No. Menu (0 untuk kembali): ", len(menu), "Menu Tidak Ditemukan")
    if pilih == 0:
        return

    target = menu[int(pilih) - 1]
    print(f"Menu dipilih: {target['nama']} (stok sekarang {target['stok']})")

    while True:
        jumlah = input("Jumlah (0 untuk kembali): ").strip()
        if jumlah == "0":
            return
        elif not jumlah.isdigit():
            print("Input harus berupa angka!")
        elif int(jumlah) > int(target["stok"]):
            print(f"Stok tidak cukup! Stok sekarang hanya {target['stok']}.")
        else:
            break

    target["stok"] = int(target["stok"]) - int(jumlah)
    simpan_menu(menu)
    print("Stok berhasil dikurangi.")
    input("Tekan Enter untuk kembali...")

# ---------- 3. Saran Stok Besok ----------
# [DIUBAH-D][DIUBAH-F][DIUBAH-G] Bagian ini paling banyak diubah.
# Dulu: datetime/timedelta, dictionary dengan key tuple, .get(), min/max,
#       rumus pembulatan -(-a // b), format :+d dan :.1f.
# Sekarang: semua pakai list + loop + if + operator // dan % (semua ada di materi).
#
# Logika saran (sama dengan sebelumnya):
#   rata-rata terjual per hari buka (maks. 7 hari terakhir) + buffer 10%, dibulatkan ke atas.

jendela_hari = 7
buffer_persen = 10


def baca_penjualan():
    # [DIUBAH-D][DIUBAH-G] dulu dictionary { (menu, tanggal): jumlah }
    # sekarang list berisi dictionary kecil: {"menu":..., "hari":..., "jumlah":...}
    penjualan = []
    try:
        df = pd.read_csv("penjualan.csv")   # [DIUBAH-A] dulu csv.DictReader
        for i in range(len(df)):
            penjualan.append({"menu": df.at[i, "menu"].lower(),
                              "hari": df.at[i, "tanggal"][:10],   # "2026-12-03 11:01:23" -> "2026-12-03"
                              "jumlah": int(df.at[i, "jumlah"])})
    except FileNotFoundError:
        print("Belum ada data penjualan!")
    return penjualan

def daftar_hari_buka(penjualan):
    # [BARU-D] kumpulan tanggal yang ada transaksi, diurutkan, ambil maks. 7 hari terakhir
    hari_buka = []
    for p in penjualan:
        if p["hari"] not in hari_buka:
            hari_buka.append(p["hari"])
    hari_buka.sort()
    if len(hari_buka) > jendela_hari:
        hari_buka = hari_buka[len(hari_buka) - jendela_hari:]
    return hari_buka

def hitung_saran(m, penjualan, hari_buka):
    nama = m["nama"].lower()
    hari_pertama = ""   # tanggal pertama menu ini laku
    total = 0           # total porsi terjual di hari_buka
    for p in penjualan:
        if p["menu"] == nama:
            if hari_pertama == "" or p["hari"] < hari_pertama:   # string tanggal bisa dibandingkan dengan <
                hari_pertama = p["hari"]
            if p["hari"] in hari_buka:
                total += p["jumlah"]

    if hari_pertama == "":
        return stok_awal, "belum ada penjualan, pakai stok awal"

    # pembagi = berapa hari buka sejak menu ini pertama laku
    pembagi = 0
    for hari in hari_buka:
        if hari >= hari_pertama:
            pembagi += 1

    # [DIUBAH-F] dulu: saran = -(-(total * (100 + buffer_persen)) // (pembagi * 100))
    # sekarang: bagi biasa pakai //, kalau ada sisa (%) tambah 1 -> pembulatan ke atas
    total_buffer = total * (100 + buffer_persen)
    saran = total_buffer // (pembagi * 100)
    if total_buffer % (pembagi * 100) != 0:
        saran += 1

    # [DIUBAH-F] dulu pakai format :.1f (rata-rata), sekarang tampilkan total & jumlah hari
    ket = f"terjual {total} porsi dalam {pembagi} hari"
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
    hari_buka = daftar_hari_buka(penjualan)   # [DIUBAH-D] dulu date.today()
    berubah = False

    for m in menu:
        saran, ket = hitung_saran(m, penjualan, hari_buka)
        selisih = saran - m["stok"]
        tanda = "+" if selisih > 0 else ""   # [DIUBAH-F] dulu {selisih:+d}, sekarang ternary (materi)
        print(f"\n{m['nama']}: stok {m['stok']}, saran {saran} ({tanda}{selisih})")
        print(f"{ket}")
        if selisih == 0:
            continue
        jawab = konfirmasi("    Terapkan saran?")
        if jawab == True:
            m["stok"] = saran
            berubah = True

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
        elif pilih == "5":
            return
        else:
            print("\nPilihan Tidak Valid!")
            input("Tekan Enter Untuk Kembali...")

def lihat_menu():
    menu = baca_menu()
    tampilan_awal()
    print("DAFTAR MENU".center(55))
    if menu:
        tampilkan_menu(menu)
    else:
        print("\nBelum Ada Menu Yang Tersedia!")
    input("Tekan Enter Untuk Kembali...")

def tambah_menu():
    menu = baca_menu()
    tampilan_awal()
    print("TAMBAH MENU".center(40))
    while True:
        nama = input("\nMasukkan Nama Menu (0 untuk kembali): ").strip().title()
        if nama == "0":
            return
        elif nama == "":
            print("Nama Menu Tidak Boleh Kosong!")
            continue
        elif "," in nama or '"' in nama:
            print("Nama Menu tidak boleh memakai koma ataupun petik")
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
        harga = input_angka("Masukkan Harga Menu: ")
        if harga <= 0:
            print("Harga harus lebih dari 0!")
        else:
            break
    while True:
        stok = input_angka("Masukkan Stok Awal: ")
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
    tampilan_awal()
    print("HAPUS MENU".center(55))
    if not menu:
        print("\nBelum Ada Menu Yang Dapat Dihapus!")
        input("Tekan Enter Untuk Kembali...")
        return
    tampilkan_menu(menu)

    pilih = pilih_nomor("\nMasukkan No. Menu yang ingin Dihapus (0 untuk kembali): ", len(menu), "Menu Tidak Ditemukan")
    if pilih == 0:
        return

    target = menu[pilih - 1]
    yakin = konfirmasi(f"\nYakin hapus {target['nama']}?")
    if yakin == True:
        menu.remove(target)
        simpan_menu(menu)
        print("\nMenu Berhasil Dihapus!")
    else:
        print("\nHapus Menu Dibatalkan")
    input("Enter Untuk Kembali...")

def ubah_menu():
    menu = baca_menu()
    tampilan_awal()
    print("UBAH MENU".center(55))
    if not menu:
        print("\nBelum Ada Menu Yang Dapat Diubah!")
        input("Tekan Enter Untuk Kembali...")
        return
    tampilkan_menu(menu)
    pilih = pilih_nomor("\nMasukkan No. Menu Yang Ingin Diubah (0 untuk kembali): ", len(menu), "Menu Tidak Ditemukan!")
    if pilih == 0:
        return
    m = menu[pilih - 1]
    print("\nData Menu Saat Ini")
    print("Nama: ", m["nama"])
    print("Harga: ", m["harga"])

    nama_baru = input("\nMasukkan Nama Menu Baru (kosongkan jika tetap): ").strip().title()
    harga_baru = input("Masukkan Harga Menu Baru (kosongkan jika tetap): ").strip()

    if nama_baru == "":
        nama_baru = m["nama"]
    elif "," in nama_baru or '"' in nama_baru:
        print("Nama Menu tidak boleh memakai koma ataupun petikk")
        input("Enter untuk kembali")
        return

    if harga_baru == "":
        harga_baru = m["harga"]
    elif not harga_baru.isdigit():
        print("\nHarga harus berupa angka")
        input("Enter untuk kembali...")
        return
    elif int(harga_baru) == 0:
        print("\nHarga harus lebih dari 0")
        input("Enter untuk kembali...")
        return
    else:
        harga_baru = int(harga_baru)

    for menu_lain in menu:
        if menu_lain != m and str(menu_lain["nama"]).lower() == nama_baru.lower():
            print("\nNama Menu Sudah Digunakan!")
            input("Tekan Enter Untuk Kembali...")
            return

    m["nama"] = nama_baru
    m["harga"] = harga_baru
    simpan_menu(menu)
    print("\nMenu Berhasil Diubah!")
    input("Tekan Enter Untuk Kembali...")

# -------------- 5. Rekap penjualan ------------------

def rekap_penjualan_owner():
    while True:
        tampilan_awal()
        print("REKAP PENJUALAN".center(55))
        print("\n1. Rekap Penjualan Keseluruhan")
        print("2. Hapus Transaksi")
        print("3. Kembali")
        pilih = input("\nPilih Menu (1-3): ")

        if pilih == "1":
            tampil_rekap()
        elif pilih == "2":
            hapus_transaksi()
        elif pilih == "3":
            return
        else:
            print("\nPilihan Tidak Valid!")
            input("Tekan Enter Untuk Kembali...")

def daftar_transaksi(df):
    # [BARU-G] dulu set(df['tanggal']) dan list.index(); sekarang loop + "not in" (materi)
    # satu transaksi = satu nilai waktu yang sama
    daftar_waktu = []
    for i in range(len(df)):
        if df.at[i, "tanggal"] not in daftar_waktu:
            daftar_waktu.append(df.at[i, "tanggal"])
    return daftar_waktu

def nomor_transaksi(df, daftar_waktu):
    # [BARU-G] dulu daftar_waktu.index(...); sekarang loop biasa
    # hasil: list nomor transaksi untuk tiap baris df
    nomor_baris = []
    for i in range(len(df)):
        for j in range(len(daftar_waktu)):
            if daftar_waktu[j] == df.at[i, "tanggal"]:
                nomor_baris.append(j + 1)
    return nomor_baris

def tampil_rekap():
    tampilan_awal()
    print("REKAP PENJUALAN KESELURUHAN".center(55))

    try:
        df = pd.read_csv("penjualan.csv")
    except FileNotFoundError:
        print("\nBelum ada data penjualan.")
        input("\nTekan Enter untuk kembali...")
        return

    if len(df) == 0:   # [DIUBAH-G] dulu df.empty
        print("\nBelum ada data penjualan")
        input("\nTekan Enter untuk kembali...")
        return

    daftar_waktu = daftar_transaksi(df)
    print()
    cetak_tabel(df, nomor_transaksi(df, daftar_waktu))
    print("(Kolom No = No. Transaksi)")
    # [DIUBAH-F][DIUBAH-G] dulu df['x'].sum() dengan format :, ; sekarang sum() biasa (materi Fungsi)
    print(f"\nTotal Transaksi     : {len(daftar_waktu)}")
    print(f"Total Item Terjual  : {sum(df['jumlah'])}")
    print(f"Total Sebelum Diskon: Rp{sum(df['subtotal'])}")
    print(f"Total Diskon        : Rp{sum(df['diskon'])}")
    print(f"Total Pendapatan    : Rp{sum(df['total'])}")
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

    if len(df) == 0:   # [DIUBAH-G] dulu df.empty
        print("\nBelum ada data penjualan.")
        input("\nTekan Enter untuk kembali...")
        return

    daftar_waktu = daftar_transaksi(df)

    # [DIUBAH-G] dulu daftar_waktu.index(...), df.values.tolist(), columns.tolist() + tabulate
    print()
    cetak_tabel(df, nomor_transaksi(df, daftar_waktu))
    print("(Kolom No = No. Transaksi)")

    pilih = pilih_nomor("\nPilih No. Transaksi yang ingin dihapus (0 untuk batal): ", len(daftar_waktu), "Transaksi Tidak Ditemukan!")
    if pilih == 0:
        return

    waktu = daftar_waktu[pilih - 1]
    yakin = konfirmasi(f"\nYakin hapus transaksi {waktu}?")
    if yakin == False:
        print("Hapus transaksi dibatalkan")
        input("\nTekan Enter untuk kembali...")
        return
    df = df[df["tanggal"] != waktu]
    df.to_csv("penjualan.csv", index=False)
    print("\nTransaksi berhasil dihapus!")
    input("Tekan Enter untuk kembali...")

# ======================= MENU KASIR =======================

# ---------- GANTI PASSWORD PERTAMA ----------

def ganti_password_pertama(username):
    user = baca_user()
    for u in user:
        if u["username"] == username:
            akun = u
            break

    if akun["wajib_ganti"] == "tidak":
        return

    tampilan_awal()
    print("GANTI PASSWORD PERTAMA".center(55))
    print("\nAnda wajib mengganti password sebelum masuk ke menu utama!")

    while True:
        pw_baru = input("\nMasukkan password baru: ").strip()
        if pw_baru == "":
            print("Password tidak boleh kosong!")
        elif "," in pw_baru or '"' in pw_baru:
            print("Tidak boleh memakai koma atau tanda kutip!")
        elif pw_baru == akun["password"]:
            print("Password tidak boleh sama dengan password dari owner!")
        else:
            ulangi = input("Ulangi Password Baru: ").strip()
            if ulangi == pw_baru:
                break
            else:
                print("Password tidak cocok!")
    akun["password"] = pw_baru
    akun["wajib_ganti"] = "tidak"
    simpan_user(user)
    print("\nPassword berhasil diubah!")
    input("Tekan Enter untuk masuk ke menu utama...")

# ---------- 1. Lihat Profil ----------

def profil(username):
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
    tampilan_awal()
    user = baca_user()
    for u in user:
        if u["username"] == username:
            akun = u
            break
    print("Profil Anda".center(55))
    print(f"Username: {akun['username']}")
    print(f"Password: {'*' * len(akun['password'])}")
    print(f"Role: {akun['role']}")
    lihat = input("\nLihat Password (y/t): ").lower()
    if lihat == "y":
        print(f"\nUsername: {akun['username']}")
        print(f"Password: {akun['password']}")
        print(f"Role: {akun['role']}")
    elif lihat == "t":
        return
    else:
        print("Input harus y/t")
    input("\nTekan Enter untuk kembali...")

def ubah_password(username):
    tampilan_awal()
    user = baca_user()
    for u in user:
        if u["username"] == username:
            pw_lama = u['password']
            break
    print("Ubah Password".center(55))
    while True:
        pw = input("\nMasukkan Password Lama Anda (0 untuk batal): ")
        if pw == "0":
            return
        elif pw == pw_lama:
            print("Password benar!")
            break
        print("Password Lama Salah")

    while True:
        pw_baru = input("Masukkan Password Baru: ")
        if pw_baru.strip() == "":
            print("Password tidak boleh kosong atau spasi")
            continue
        elif pw_baru == pw_lama:
            print("Password tidak boleh sama")
            continue
        elif "," in pw_baru or '"' in pw_baru:
            print("Tidak boleh memakai koma atau tanda kutip!")
        else:
            break
    while True:
        ulang = input("Ulangi Password Baru: ").strip()
        if ulang == pw_baru:
            break
        print("Password tidak cocok, coba lagi")

    for u in user:
        if u['username'] == username:
            u['password'] = pw_baru
            break
    simpan_user(user)
    print("\nPassword berhasil diubah")
    input("Tekan enter untuk kembali ")

# ---------- 2. Transaksi ----------

def transaksi(username):
    tampilan_awal()
    print("TRANSAKSI".center(55))

    while True:
        print("Tipe Pesanan")
        print("1. Dine In")
        print("2. Take Away")
        print("3. Kembali")
        tipe = input("Pilih Tipe Pesanan (1/2/3): ")
        if tipe == "1" or tipe == "2" or tipe == "3":
            break
        print("Masukkan Angka 1,2 atau 3!")
        input("\nEnter untuk melanjutkan...")
        os.system('cls')
        tampilan_awal()
        print("TRANSAKSI".center(55))

    no_meja = "-"
    tipe_pesanan = "Take Away"
    if tipe == "1":
        tipe_pesanan = "Dine In"
        while True:
            no_meja = input("Masukkan No. Meja: ").strip()
            if no_meja == "0":
                print("No meja tidak boleh 0")
                continue
            if not no_meja.isdigit():
                print("No. meja harus berupa angka")
                continue
            break
    if tipe == "3":
        return

    # [DIUBAH-A][DIUBAH-G] dulu menu dibaca sebagai DataFrame + .copy() + .at;
    # sekarang pakai baca_menu() (list of dictionary) supaya konsisten dengan menu pemilik
    menu = baca_menu()
    if len(menu) == 0:   # [DIUBAH-G] dulu menu.empty
        print("\nBelum ada menu yang tersedia!")
        input("Tekan Enter untuk kembali...")
        return
    print("\nDaftar Menu Kafe Kaching:")
    tampilkan_menu(menu)

    pesanan = []

    while True:
        print(f"\nOrderan Menu ke-{len(pesanan) + 1}")
        no_menu = input_angka("Masukkan No Menu yang ingin Dipesan (0 untuk batal): ")
        if no_menu == 0:
            return
        elif no_menu <= 0 or no_menu > len(menu):
            print("No Menu tidak Tersedia")
            continue
        jumlah = input_angka("Masukkan Jumlah Pesanan: ")
        if jumlah <= 0:
            print("Minimal Pembelian 1 Porsi")
            continue

        idx = no_menu - 1
        stok = menu[idx]["stok"]
        if stok == 0:
            print("Menu Telah Habis")
            continue
        elif jumlah > stok:
            print(f"Stok kurang, saat ini hanya tersisa {stok} porsi")
            continue

        menu[idx]["stok"] = stok - jumlah
        harga = menu[idx]["harga"]

        pesanan.append({
            "menu" : menu[idx]["nama"],
            "jumlah" : jumlah,
            "harga" : harga,
            "subtotal" : harga * jumlah,
        })
        print("Berhasil Ditambahkan ke Pesanan")

        tambah_pesanan = konfirmasi("Tambah Pesanan?")
        if tambah_pesanan == False:
            break

    persen_diskon = 0   # [DIUBAH-F] nama diperbaiki (dulu persen_dsikon); nilainya persen utuh (5), bukan 0.05
    status_member = "Bukan Member"
    member = konfirmasi("\nPunya Member?")
    if member == True:
        data_member = baca_member()
        # [DIUBAH-G] dulu data_member["nomor telpon"].values; sekarang casting list() (materi Sequential)
        daftar_telp = list(data_member["nomor telpon"])
        while True:
            no_telp = input("Masukkan No. Telpon Member (b untuk batal): ").strip()
            if no_telp.lower() == "b":
                break
            elif not no_telp.isdigit():
                print("No Telpon harus berupa angka!")
                continue
            elif no_telp in daftar_telp:
                persen_diskon = 5
                status_member = "Member"
                break
            else:
                print("Member tidak ditemukan, coba lagi!")

    total_belanja = 0
    for p in pesanan:
        total_belanja += p["subtotal"]

    # [DIUBAH-F] dulu round(total_belanja * 0.05); sekarang pakai * dan // (dibulatkan ke bawah,
    # selisih paling besar Rp1 dibanding sebelumnya)
    total_diskon = total_belanja * persen_diskon // 100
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
    waktu = waktu_sekarang()   # [DIUBAH-D] dulu pd.Timestamp.now().strftime(...)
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
    if persen_diskon > 0:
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

    # [DIUBAH-A][DIUBAH-C] dulu to_csv(mode="a", header=not os.path.exists(...))
    # sekarang pola CRUD di materi: baca file -> concat -> to_csv. Kalau file belum ada: buat baru.
    try:
        riwayat = pd.read_csv("penjualan.csv")
        riwayat = pd.concat([riwayat, pd.DataFrame(data_pesanan)], ignore_index=True)
    except FileNotFoundError:
        riwayat = pd.DataFrame(data_pesanan)
    riwayat.to_csv("penjualan.csv", index=False)
    simpan_menu(menu)

    input("\nTekan Enter untuk kembali ke menu...")

# ---------- 3. Rekap Penjualan ----------

def rekap_penjualan():
    tampilan_awal()
    print("REKAP PENJUALAN HARI INI".center(55))

    try:
        df = pd.read_csv("penjualan.csv")
    except FileNotFoundError:
        print("\nBelum ada data penjualan.")
        input("\nTekan Enter untuk kembali...")
        return

    # [DIUBAH-D] dulu pd.to_datetime + .dt.normalize() + pd.Timestamp.today()
    # sekarang: cocokkan 10 huruf pertama tanggal ("2026-12-03") dengan tanggal hari ini
    hari_ini = waktu_sekarang()[:10]
    baris_hari_ini = []
    for i in range(len(df)):
        if df.at[i, "tanggal"][:10] == hari_ini:
            baris_hari_ini.append(i)

    if len(baris_hari_ini) == 0:   # [DIUBAH-G] dulu hasil.empty
        print("\nBelum ada penjualan hari ini.")
    else:
        hasil = df.iloc[baris_hari_ini]   # iloc dengan list baris (materi Filtering data)
        print()
        tampilkan_tabel(hasil)
        print(f"\nTotal sebelum diskon : {sum(hasil['subtotal'])}")   # [DIUBAH-G] dulu .sum()
        print(f"Total diskon         : {sum(hasil['diskon'])}")
        print(f"Total pendapatan     : {sum(hasil['total'])}")

    input("\nTekan Enter untuk kembali ke menu...")

# ---------- 4. Kelola Member ----------

def lihat_member():
    tampilan_awal()
    print("Daftar Member")
    member = baca_member()
    if len(member) == 0:
        print("Belum Ada Member")
    else:
        tampilkan_tabel(member)   # [DIUBAH-B][DIUBAH-G] dulu .copy() dan index += 1
    input("\nTekan Enter untuk Kembali")

def tambah_member():
    tampilan_awal()
    print("Tambah Akun Member".center(55))
    member = baca_member()
    daftar_telp = list(member["nomor telpon"])   # [DIUBAH-G] dulu .values
    while True:
        nama = input("\nMasukkan Nama (0 untuk batal): ").strip()
        if nama.lower() == "0":
            return
        elif not nama.isalpha():
            print("Nama hanya boleh berisi huruf")
        else:
            break
    while True:
        nomor = input("Masukkan Nomor Telpon (0 untuk batal): ").strip()
        if nomor == "0":
            return
        elif not nomor.isdigit():
            print("Nomor Telpon harus berupa angka!")
        elif len(nomor) < 10 or len(nomor) > 12:
            print("Nomor Telpon harus 10 sampai 12 digit")
        elif nomor in daftar_telp:
            print("Nomor Telpon sudah terdaftar")
        else:
            break

    # [DIUBAH-A] dulu to_csv(mode="a", header=False); sekarang pola CRUD materi: concat -> to_csv
    data_baru = pd.DataFrame([{"nama": nama, "nomor telpon": nomor}])
    member = pd.concat([member, data_baru], ignore_index=True)
    member.to_csv("member.csv", index=False)
    print("Member berhasil ditambahkan!")
    input("Tekan enter untuk kembali...")

def hapus_member():
    tampilan_awal()
    print("Hapus Akun Member".center(55))
    member = baca_member()
    if len(member) == 0:
        print("Belum ada member")
        input("Tekan enter untuk kembali...")
        return
    tampilkan_tabel(member)   # [DIUBAH-B][DIUBAH-G] dulu .copy() dan index += 1

    pilih = pilih_nomor("Pilih No. Member yang ingin Dihapus (0 untuk batal): ", len(member), "Member tidak ditemukan")
    if pilih == 0:
        return
    idx = pilih - 1
    yakin = konfirmasi(f"Yakin hapus {member.at[idx, 'nama']}?")
    if yakin == True:
        member = member.drop(idx)
        member.to_csv("member.csv", index=False)
        print("Member berhasil dihapus")
    else:
        print("Hapus Member dibatalkan")
    input("Tekan enter untuk kembali")

def ubah_member():
    tampilan_awal()
    print("Ubah Akun Member".center(55))
    member = baca_member()
    if len(member) == 0:
        print("Belum Ada Member")
        input("Tekan enter untuk kembali...")
        return

    tampilkan_tabel(member)   # [DIUBAH-B][DIUBAH-G] dulu .copy() dan index += 1

    pilih = pilih_nomor("Pilih No Member yang ingin diubah (0 untuk batal): ", len(member), "Member tidak ditemukan")
    if pilih == 0:
        return

    idx = pilih - 1
    while True:
        nama_baru = input("Masukkan Nama Baru: ").strip()
        if not nama_baru.isalpha():
            print("Nama hanya boleh berisi huruf")
        else:
            break

    while True:
        nomor_baru = input("Masukkan Nomor Telpon Baru: ").strip()
        if not nomor_baru.isdigit():
            print("Nomor Telpon harus berupa angka!")
        elif len(nomor_baru) < 10 or len(nomor_baru) > 12:
            print("Nomor Telpon harus 10 sampai 12 digit!")
        else:
            dipakai = False
            for i in range(len(member)):
                if i != idx and member.at[i, "nomor telpon"] == nomor_baru:
                    dipakai = True
            if dipakai == True:
                print("Nomor Telpon sudah dipakai")
            else:
                break

    member.at[idx, "nama"] = nama_baru
    member.at[idx, "nomor telpon"] = nomor_baru
    member.to_csv("member.csv", index=False)
    print("Data member berhasil diubah")
    input("\nTekan enter untuk kembali...")

def kelola_member():
    while True:
        tampilan_awal()
        print("MENU KELOLA MEMBER".center(55))
        print("\n1. Lihat Daftar Member")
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
            print("\nLogout Berhasil")
            input("Tekan Enter untuk Login Kembali...")
            return
        else:
            print("\nMenu Tidak Tersedia")
            input("Enter untuk melanjutkan...")

login()
