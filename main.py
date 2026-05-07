# ============================================================
#   SISTEM REKOMENDASI MENU DIET BERDASARKAN KALORI
#   Materi: Tipe Data, Variabel, Operator, Percabangan,
#           Conditional Statement, Looping, Array (List)
# ============================================================

# ── ARRAY (LIST) – Database Menu Makanan ──────────────────────
# Setiap menu: [nama, kalori, protein(g), karbohidrat(g), lemak(g)]
database_menu = [
    # Sarapan
    ["Oatmeal + Buah", 250, 8, 45, 5, "Sarapan"],
    ["Telur Rebus 2 butir", 150, 12, 1, 10, "Sarapan"],
    ["Roti Gandum + Selai Kacang", 320, 10, 38, 14, "Sarapan"],
    ["Smoothie Pisang Susu", 280, 7, 52, 4, "Sarapan"],
    ["Nasi Merah + Ayam Panggang", 380, 28, 55, 8, "Sarapan"],

    # Makan Siang
    ["Salad Ayam + Sayur", 300, 30, 15, 10, "Makan Siang"],
    ["Nasi + Ikan Bakar + Sayur", 450, 35, 60, 10, "Makan Siang"],
    ["Sup Sayuran + Tahu", 200, 12, 25, 6, "Makan Siang"],
    ["Gado-Gado", 380, 18, 42, 16, "Makan Siang"],
    ["Nasi Goreng Sayur", 420, 14, 68, 10, "Makan Siang"],

    # Makan Malam
    ["Tumis Brokoli + Tempe", 280, 20, 30, 12, "Makan Malam"],
    ["Sop Ayam Bening", 250, 25, 18, 8, "Makan Malam"],
    ["Pecel Sayur + Nasi Merah", 350, 15, 60, 10, "Makan Malam"],
    ["Ikan Kukus + Sayur Rebus", 300, 32, 20, 7, "Makan Malam"],
    ["Mie Rebus + Telur", 400, 16, 65, 12, "Makan Malam"],

    # Camilan
    ["Apel + Kacang Almond", 180, 4, 28, 8, "Camilan"],
    ["Yogurt Rendah Lemak", 120, 8, 15, 2, "Camilan"],
    ["Pisang", 90, 1, 23, 0, "Camilan"],
    ["Kacang Tanah Sangrai", 160, 7, 10, 12, "Camilan"],
    ["Edamame Rebus", 120, 10, 9, 5, "Camilan"],
]


# ── FUNGSI-FUNGSI ─────────────────────────────────────────────

def hitung_bmi(berat_kg, tinggi_cm):
    """Menghitung Body Mass Index (BMI)"""
    # Tipe data: float, operator aritmatika
    tinggi_m = tinggi_cm / 100          # Konversi cm → meter
    bmi = berat_kg / (tinggi_m ** 2)    # Operator: /, **
    return round(bmi, 2)


def kategori_bmi(bmi):
    """Menentukan kategori BMI menggunakan Conditional Statement (if-elif-else)"""
    if bmi < 18.5:
        return "Kekurangan Berat Badan"
    elif bmi < 25.0:
        return "Normal"
    elif bmi < 30.0:
        return "Kelebihan Berat Badan"
    else:
        return "Obesitas"


def hitung_bmr(berat_kg, tinggi_cm, usia, jenis_kelamin):
    """
    Menghitung Basal Metabolic Rate (BMR) – Rumus Harris-Benedict
    Kalori minimum yang dibutuhkan tubuh saat istirahat total
    """
    if jenis_kelamin.lower() in ["l", "laki-laki"]:
        # Rumus BMR Pria
        bmr = 88.362 + (13.397 * berat_kg) + (4.799 * tinggi_cm) - (5.677 * usia)
    else:
        # Rumus BMR Wanita
        bmr = 447.593 + (9.247 * berat_kg) + (3.098 * tinggi_cm) - (4.330 * usia)
    return round(bmr, 2)


def hitung_tdee(bmr, level_aktivitas):
    """
    Menghitung Total Daily Energy Expenditure (TDEE)
    TDEE = Kalori yang benar-benar dibutuhkan per hari
    """
    # Array/Dictionary faktor aktivitas
    faktor = {
        "1": 1.2,    # Tidak aktif (duduk seharian)
        "2": 1.375,  # Ringan (olahraga 1-3x/minggu)
        "3": 1.55,   # Sedang (olahraga 3-5x/minggu)
        "4": 1.725,  # Aktif (olahraga 6-7x/minggu)
        "5": 1.9,    # Sangat aktif (latihan berat 2x/hari)
    }
    faktor_nilai = faktor.get(level_aktivitas, 1.2)
    return round(bmr * faktor_nilai, 2)


def hitung_target_kalori(tdee, tujuan):
    """
    Menentukan target kalori harian berdasarkan tujuan diet
    Menggunakan Percabangan (conditional statement)
    """
    if tujuan == "1":           # Turun berat badan
        target = tdee - 400     # Defisit 400 kalori
        keterangan = "Defisit kalori 400 kcal/hari"
    elif tujuan == "2":         # Jaga berat badan
        target = tdee           # Kalori seimbang
        keterangan = "Kalori seimbang (maintenance)"
    elif tujuan == "3":         # Naik berat badan
        target = tdee + 400     # Surplus 400 kalori
        keterangan = "Surplus kalori 400 kcal/hari"
    else:
        target = tdee
        keterangan = "Default maintenance"

    return round(target, 2), keterangan


def rekomendasikan_menu(target_kalori, tujuan):
    """
    Merekomendasikan menu makanan menggunakan Looping (for loop)
    dan menyimpan hasil ke dalam Array (list)
    """
    # Variabel untuk menyimpan hasil rekomendasi (Array)
    rekomendasi = []

    # Batas kalori per kategori waktu makan (pembagian target)
    # Sarapan: 25%, Siang: 35%, Malam: 30%, Camilan: 10%
    batas = {
        "Sarapan":     target_kalori * 0.25,
        "Makan Siang": target_kalori * 0.35,
        "Makan Malam": target_kalori * 0.30,
        "Camilan":     target_kalori * 0.10,
    }

    # Toleransi kalori ±20%
    toleransi = 0.20

    # LOOPING: Iterasi setiap kategori waktu makan
    for waktu, batas_kalori in batas.items():
        kalori_min = batas_kalori * (1 - toleransi)
        kalori_max = batas_kalori * (1 + toleransi)

        kandidat = []

        # LOOPING: Filter menu dari database
        for menu in database_menu:
            nama, kalori, protein, karbo, lemak, kategori = menu

            # Conditional: cocokkan waktu dan rentang kalori
            if kategori == waktu and kalori_min <= kalori <= kalori_max:
                kandidat.append(menu)

        # Jika tidak ada kandidat dalam toleransi, ambil yang paling dekat
        if not kandidat:
            menu_waktu = [m for m in database_menu if m[5] == waktu]
            if menu_waktu:
                # Sorting: cari menu dengan selisih kalori terkecil
                kandidat = [min(menu_waktu, key=lambda m: abs(m[1] - batas_kalori))]

        if kandidat:
            # Pilih menu terbaik (yang paling mendekati target)
            pilihan = min(kandidat, key=lambda m: abs(m[1] - batas_kalori))
            rekomendasi.append({
                "waktu":   waktu,
                "menu":    pilihan[0],
                "kalori":  pilihan[1],
                "protein": pilihan[2],
                "karbo":   pilihan[3],
                "lemak":   pilihan[4],
            })

    return rekomendasi


def tampilkan_hasil(nama, bmi, kategori_b, bmr, tdee, target, keterangan_target, rekomendasi):
    """Menampilkan seluruh hasil analisis dan rekomendasi"""
    sep = "=" * 55

    print(f"\n{sep}")
    print(f"  HASIL ANALISIS & REKOMENDASI DIET")
    print(f"  untuk: {nama.upper()}")
    print(sep)

    # ── Info BMI ──
    print(f"\n  📊 ANALISIS TUBUH")
    print(f"  {'BMI':<25}: {bmi}")
    print(f"  {'Kategori BMI':<25}: {kategori_b}")
    print(f"  {'BMR (kalori dasar)':<25}: {bmr} kcal/hari")
    print(f"  {'TDEE (kebutuhan total)':<25}: {tdee} kcal/hari")

    print(f"\n  🎯 TARGET KALORI HARIAN")
    print(f"  {keterangan_target}")
    print(f"  Target: {target} kcal/hari")

    # ── Rekomendasi Menu ──
    print(f"\n  🍽️  REKOMENDASI MENU HARI INI")
    print(f"  {'-' * 51}")

    total_kalori = 0
    total_protein = 0
    total_karbo   = 0
    total_lemak   = 0

    # LOOPING: Tampilkan setiap waktu makan
    for item in rekomendasi:
        print(f"\n  ⏰ {item['waktu'].upper()}")
        print(f"     Menu    : {item['menu']}")
        print(f"     Kalori  : {item['kalori']} kcal")
        print(f"     Protein : {item['protein']} g")
        print(f"     Karbo   : {item['karbo']} g")
        print(f"     Lemak   : {item['lemak']} g")

        # Operator += untuk akumulasi total
        total_kalori  += item['kalori']
        total_protein += item['protein']
        total_karbo   += item['karbo']
        total_lemak   += item['lemak']

    print(f"\n  {'-' * 51}")
    print(f"  📈 TOTAL NUTRISI HARIAN")
    print(f"  {'Total Kalori':<25}: {total_kalori} kcal")
    print(f"  {'Total Protein':<25}: {total_protein} g")
    print(f"  {'Total Karbohidrat':<25}: {total_karbo} g")
    print(f"  {'Total Lemak':<25}: {total_lemak} g")

    # Selisih dari target
    selisih = total_kalori - target
    if abs(selisih) <= 100:
        status = "✅ Sesuai target!"
    elif selisih < 0:
        status = f"⬇️  Kurang {abs(selisih)} kcal dari target"
    else:
        status = f"⬆️  Lebih {selisih} kcal dari target"

    print(f"\n  Status: {status}")
    print(f"{sep}\n")


# ── PROGRAM UTAMA ─────────────────────────────────────────────

def main():
    """Fungsi utama — alur program mengikuti flowchart"""
    print("=" * 55)
    print("   SISTEM REKOMENDASI MENU DIET BERDASARKAN KALORI")
    print("=" * 55)

    # Variabel flag untuk looping (while loop)
    lanjut = True

    while lanjut:
        print("\n📝 MASUKKAN DATA ANDA\n")

        # ── INPUT DATA ────────────────────────────────────────
        # Tipe data: string
        nama = input("  Nama                          : ")

        # Tipe data: int
        usia = int(input("  Usia (tahun)                  : "))

        # Tipe data: string (validasi dengan conditional)
        jenis_kelamin = input("  Jenis Kelamin (L/P)           : ")

        # Tipe data: float
        berat = float(input("  Berat Badan (kg)              : "))
        tinggi = float(input("  Tinggi Badan (cm)             : "))

        print("\n  Level Aktivitas:")
        print("  1. Tidak aktif (duduk seharian)")
        print("  2. Ringan (olahraga 1-3x/minggu)")
        print("  3. Sedang (olahraga 3-5x/minggu)")
        print("  4. Aktif (olahraga 6-7x/minggu)")
        print("  5. Sangat aktif (latihan berat 2x/hari)")
        aktivitas = input("  Pilih level aktivitas [1-5]   : ")

        print("\n  Tujuan Diet:")
        print("  1. Menurunkan Berat Badan")
        print("  2. Menjaga Berat Badan")
        print("  3. Menaikkan Berat Badan")
        tujuan = input("  Pilih tujuan [1-3]            : ")

        # ── PROSES KALKULASI ──────────────────────────────────
        bmi = hitung_bmi(berat, tinggi)
        kat_bmi = kategori_bmi(bmi)
        bmr = hitung_bmr(berat, tinggi, usia, jenis_kelamin)
        tdee = hitung_tdee(bmr, aktivitas)
        target, ket_target = hitung_target_kalori(tdee, tujuan)

        # ── REKOMENDASI MENU ──────────────────────────────────
        rekomendasi = rekomendasikan_menu(target, tujuan)

        if not rekomendasi:
            print("\n  ❌ Tidak ada menu yang sesuai. Coba lagi.")
        else:
            tampilkan_hasil(nama, bmi, kat_bmi, bmr, tdee, target, ket_target, rekomendasi)

        # ── LOOPING KEMBALI ───────────────────────────────────
        ulang = input("  Analisis untuk orang lain? (y/n): ").lower()
        # Conditional: cek jawaban pengguna
        if ulang != "y":
            lanjut = False   # Hentikan while loop

    print("\n  Terima kasih! Program selesai. 👋\n")


# Entry point program
if __name__ == "__main__":
    main()