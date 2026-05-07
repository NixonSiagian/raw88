# ============================================================
#   SISTEM REKOMENDASI MENU DIET BERDASARKAN KALORI
# ============================================================

# Setiap menu: [nama, kalori, protein(g), karbohidrat(g), lemak(g), kategori]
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


def hitung_bmi(berat_kg, tinggi_cm):
    """Menghitung Body Mass Index (BMI)."""
    if tinggi_cm <= 0:
        raise ValueError("Tinggi badan harus lebih dari 0 cm.")
    if berat_kg <= 0:
        raise ValueError("Berat badan harus lebih dari 0 kg.")
    tinggi_m = tinggi_cm / 100
    bmi = berat_kg / (tinggi_m ** 2)
    return round(bmi, 2)


def kategori_bmi(bmi):
    """Menentukan kategori BMI."""
    if bmi < 18.5:
        return "Kekurangan Berat Badan"
    if bmi < 25.0:
        return "Normal"
    if bmi < 30.0:
        return "Kelebihan Berat Badan"
    return "Obesitas"


def hitung_bmr(berat_kg, tinggi_cm, usia, jenis_kelamin):
    """
    Menghitung Basal Metabolic Rate (BMR) – Rumus Harris-Benedict.
    Kalori minimum yang dibutuhkan tubuh saat istirahat total.
    """
    if jenis_kelamin.lower() in {"l", "laki-laki", "pria"}:
        bmr = 88.362 + (13.397 * berat_kg) + (4.799 * tinggi_cm) - (5.677 * usia)
    else:
        bmr = 447.593 + (9.247 * berat_kg) + (3.098 * tinggi_cm) - (4.330 * usia)
    return round(bmr, 2)


def hitung_tdee(bmr, level_aktivitas):
    """Menghitung Total Daily Energy Expenditure (TDEE)."""
    faktor = {
        "1": 1.2,
        "2": 1.375,
        "3": 1.55,
        "4": 1.725,
        "5": 1.9,
    }
    faktor_nilai = faktor.get(level_aktivitas, 1.2)
    return round(bmr * faktor_nilai, 2)


def hitung_target_kalori(tdee, tujuan):
    """Menentukan target kalori harian berdasarkan tujuan diet."""
    if tujuan == "1":
        target = tdee - 400
        keterangan = "Defisit kalori 400 kcal/hari"
    elif tujuan == "2":
        target = tdee
        keterangan = "Kalori seimbang (maintenance)"
    elif tujuan == "3":
        target = tdee + 400
        keterangan = "Surplus kalori 400 kcal/hari"
    else:
        target = tdee
        keterangan = "Default maintenance"

    return round(target, 2), keterangan


def rekomendasikan_menu(target_kalori):
    """Merekomendasikan menu makanan berdasarkan target kalori."""
    batas = {
        "Sarapan": target_kalori * 0.25,
        "Makan Siang": target_kalori * 0.35,
        "Makan Malam": target_kalori * 0.30,
        "Camilan": target_kalori * 0.10,
    }
    toleransi = 0.20

    menu_per_waktu = {}
    for menu in database_menu:
        menu_per_waktu.setdefault(menu[5], []).append(menu)

    rekomendasi = []
    for waktu, batas_kalori in batas.items():
        kalori_min = batas_kalori * (1 - toleransi)
        kalori_max = batas_kalori * (1 + toleransi)

        menu_waktu = menu_per_waktu.get(waktu, [])
        kandidat = [
            menu
            for menu in menu_waktu
            if kalori_min <= menu[1] <= kalori_max
        ]

        if not kandidat and menu_waktu:
            kandidat = [
                min(menu_waktu, key=lambda m: abs(m[1] - batas_kalori))
            ]

        if not kandidat:
            continue

        pilihan = min(kandidat, key=lambda m: abs(m[1] - batas_kalori))
        rekomendasi.append({
            "waktu": waktu,
            "menu": pilihan[0],
            "kalori": pilihan[1],
            "protein": pilihan[2],
            "karbo": pilihan[3],
            "lemak": pilihan[4],
        })

    return rekomendasi


def tampilkan_hasil(
    nama,
    bmi,
    kategori_b,
    bmr,
    tdee,
    target,
    keterangan_target,
    rekomendasi,
):
    """Menampilkan seluruh hasil analisis dan rekomendasi."""
    sep = "=" * 55

    print(f"\n{sep}")
    print("  HASIL ANALISIS & REKOMENDASI DIET")
    print(f"  untuk: {nama.upper()}")
    print(sep)

    print("\n  📊 ANALISIS TUBUH")
    print(f"  {'BMI':<25}: {bmi}")
    print(f"  {'Kategori BMI':<25}: {kategori_b}")
    print(f"  {'BMR (kalori dasar)':<25}: {bmr} kcal/hari")
    print(f"  {'TDEE (kebutuhan total)':<25}: {tdee} kcal/hari")

    print("\n  🎯 TARGET KALORI HARIAN")
    print(f"  {keterangan_target}")
    print(f"  Target: {target} kcal/hari")

    print("\n  🍽️  REKOMENDASI MENU HARI INI")
    print(f"  {'-' * 51}")

    total_kalori = 0
    total_protein = 0
    total_karbo = 0
    total_lemak = 0

    for item in rekomendasi:
        print(f"\n  ⏰ {item['waktu'].upper()}")
        print(f"     Menu    : {item['menu']}")
        print(f"     Kalori  : {item['kalori']} kcal")
        print(f"     Protein : {item['protein']} g")
        print(f"     Karbo   : {item['karbo']} g")
        print(f"     Lemak   : {item['lemak']} g")

        total_kalori += item["kalori"]
        total_protein += item["protein"]
        total_karbo += item["karbo"]
        total_lemak += item["lemak"]

    print(f"\n  {'-' * 51}")
    print("  📈 TOTAL NUTRISI HARIAN")
    print(f"  {'Total Kalori':<25}: {total_kalori} kcal")
    print(f"  {'Total Protein':<25}: {total_protein} g")
    print(f"  {'Total Karbohidrat':<25}: {total_karbo} g")
    print(f"  {'Total Lemak':<25}: {total_lemak} g")

    selisih = round(total_kalori - target, 2)
    if abs(selisih) <= 100:
        status = "✅ Sesuai target!"
    elif selisih < 0:
        status = f"⬇️  Kurang {abs(selisih)} kcal dari target"
    else:
        status = f"⬆️  Lebih {selisih} kcal dari target"

    print(f"\n  Status: {status}")
    print(f"{sep}\n")


def minta_teks(prompt, nama_field):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(f"  {nama_field} tidak boleh kosong.")


def minta_int(prompt, nama_field, min_value=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"  {nama_field} harus berupa angka.")
            continue
        if min_value is not None and value < min_value:
            print(f"  {nama_field} minimal {min_value}.")
            continue
        return value


def minta_float(prompt, nama_field, min_value=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print(f"  {nama_field} harus berupa angka.")
            continue
        if min_value is not None and value < min_value:
            print(f"  {nama_field} minimal {min_value}.")
            continue
        return value


def minta_pilihan(prompt, pilihan_valid, pesan_gagal):
    while True:
        value = input(prompt).strip()
        if value in pilihan_valid:
            return value
        print(f"  {pesan_gagal}")


def minta_jenis_kelamin(prompt):
    pilihan = {
        "l": "l",
        "laki-laki": "l",
        "pria": "l",
        "p": "p",
        "perempuan": "p",
        "wanita": "p",
    }
    while True:
        value = input(prompt).strip().lower()
        if value in pilihan:
            return pilihan[value]
        print("  Pilihan tidak valid. Masukkan L atau P.")


# ── PROGRAM UTAMA ─────────────────────────────────────────────


def main():
    """Fungsi utama — alur program mengikuti flowchart."""
    print("=" * 55)
    print("   SISTEM REKOMENDASI MENU DIET BERDASARKAN KALORI")
    print("=" * 55)

    while True:
        print("\n📝 MASUKKAN DATA ANDA\n")

        nama = minta_teks("  Nama                          : ", "Nama")
        usia = minta_int("  Usia (tahun)                  : ", "Usia", min_value=1)
        jenis_kelamin = minta_jenis_kelamin("  Jenis Kelamin (L/P)           : ")
        berat = minta_float("  Berat Badan (kg)              : ", "Berat badan", min_value=1)
        tinggi = minta_float("  Tinggi Badan (cm)             : ", "Tinggi badan", min_value=1)

        print("\n  Level Aktivitas:")
        print("  1. Tidak aktif (duduk seharian)")
        print("  2. Ringan (olahraga 1-3x/minggu)")
        print("  3. Sedang (olahraga 3-5x/minggu)")
        print("  4. Aktif (olahraga 6-7x/minggu)")
        print("  5. Sangat aktif (latihan berat 2x/hari)")
        aktivitas = minta_pilihan(
            "  Pilih level aktivitas [1-5]   : ",
            {"1", "2", "3", "4", "5"},
            "Pilihan tidak valid. Pilih 1-5.",
        )

        print("\n  Tujuan Diet:")
        print("  1. Menurunkan Berat Badan")
        print("  2. Menjaga Berat Badan")
        print("  3. Menaikkan Berat Badan")
        tujuan = minta_pilihan(
            "  Pilih tujuan [1-3]            : ",
            {"1", "2", "3"},
            "Pilihan tidak valid. Pilih 1-3.",
        )

        try:
            bmi = hitung_bmi(berat, tinggi)
        except ValueError as exc:
            print(f"\n  ❌ {exc}")
            continue

        kat_bmi = kategori_bmi(bmi)
        bmr = hitung_bmr(berat, tinggi, usia, jenis_kelamin)
        tdee = hitung_tdee(bmr, aktivitas)
        target, ket_target = hitung_target_kalori(tdee, tujuan)

        rekomendasi = rekomendasikan_menu(target)
        if not rekomendasi:
            print("\n  ❌ Tidak ada menu yang sesuai. Coba lagi.")
        else:
            tampilkan_hasil(nama, bmi, kat_bmi, bmr, tdee, target, ket_target, rekomendasi)

        ulang = input("  Analisis untuk orang lain? (y/n): ").strip().lower()
        if ulang != "y":
            break

    print("\n  Terima kasih! Program selesai. 👋\n")


if __name__ == "__main__":
    main()
