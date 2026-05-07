import random

# ── Database Menu ─────────────────────────────────────────────

# Format: [nama, kalori, protein(g), karbohidrat(g), lemak(g), waktu_makan]

MENU_DB = [
# Sarapan
[“Oatmeal + Buah”,                250,  8, 45,  5, “Sarapan”],
[“Telur Rebus 2 butir”,           150, 12,  1, 10, “Sarapan”],
[“Roti Gandum + Selai Kacang”,    320, 10, 38, 14, “Sarapan”],
[“Smoothie Pisang Susu”,          280,  7, 52,  4, “Sarapan”],
[“Nasi Merah + Ayam Panggang”,    380, 28, 55,  8, “Sarapan”],
# Makan Siang
[“Salad Ayam + Sayur”,            300, 30, 15, 10, “Makan Siang”],
[“Nasi + Ikan Bakar + Sayur”,     450, 35, 60, 10, “Makan Siang”],
[“Sup Sayuran + Tahu”,            200, 12, 25,  6, “Makan Siang”],
[“Gado-Gado”,                     380, 18, 42, 16, “Makan Siang”],
[“Nasi Goreng Sayur”,             420, 14, 68, 10, “Makan Siang”],
# Makan Malam
[“Tumis Brokoli + Tempe”,         280, 20, 30, 12, “Makan Malam”],
[“Sop Ayam Bening”,               250, 25, 18,  8, “Makan Malam”],
[“Pecel Sayur + Nasi Merah”,      350, 15, 60, 10, “Makan Malam”],
[“Ikan Kukus + Sayur Rebus”,      300, 32, 20,  7, “Makan Malam”],
[“Mie Rebus + Telur”,             400, 16, 65, 12, “Makan Malam”],
# Camilan
[“Apel + Kacang Almond”,          180,  4, 28,  8, “Camilan”],
[“Yogurt Rendah Lemak”,           120,  8, 15,  2, “Camilan”],
[“Pisang”,                         90,  1, 23,  0, “Camilan”],
[“Kacang Tanah Sangrai”,          160,  7, 10, 12, “Camilan”],
[“Edamame Rebus”,                 120, 10,  9,  5, “Camilan”],
]

ACTIVITY_FACTORS = {
“1”: 1.2,
“2”: 1.375,
“3”: 1.55,
“4”: 1.725,
“5”: 1.9,
}

MEAL_SPLIT = {
“Sarapan”:     0.25,
“Makan Siang”: 0.35,
“Makan Malam”: 0.30,
“Camilan”:     0.10,
}

SEP = “=” * 55

# ── Kalkulasi ─────────────────────────────────────────────────

def hitung_bmi(berat_kg: float, tinggi_cm: float) -> float:
tinggi_m = tinggi_cm / 100
return round(berat_kg / (tinggi_m * tinggi_m), 2)

def kategori_bmi(bmi: float) -> str:
if bmi < 18.5:
return “Kekurangan Berat Badan”
elif bmi < 25.0:
return “Normal”
elif bmi < 30.0:
return “Kelebihan Berat Badan”
return “Obesitas”

def hitung_bmr(berat_kg: float, tinggi_cm: float, usia: int, jenis_kelamin: str) -> float:
if jenis_kelamin in (“l”, “laki-laki”):
bmr = 88.362 + (13.397 * berat_kg) + (4.799 * tinggi_cm) - (5.677 * usia)
else:
bmr = 447.593 + (9.247 * berat_kg) + (3.098 * tinggi_cm) - (4.330 * usia)
return round(bmr, 2)

def hitung_tdee(bmr: float, level_aktivitas: str) -> float:
faktor = ACTIVITY_FACTORS.get(level_aktivitas, 1.2)
return round(bmr * faktor, 2)

def hitung_target_kalori(tdee: float, tujuan: str) -> tuple[float, str]:
if tujuan == “1”:
return round(tdee - 400, 2), “Defisit kalori 400 kcal/hari”
elif tujuan == “3”:
return round(tdee + 400, 2), “Surplus kalori 400 kcal/hari”
return round(tdee, 2), “Kalori seimbang (maintenance)”

# ── Rekomendasi Menu ──────────────────────────────────────────

def cari_kandidat(waktu: str, target_kalori: float) -> list:
batas = target_kalori * MEAL_SPLIT[waktu]
lo, hi = batas * 0.75, batas * 1.25

```
kandidat = [m for m in MENU_DB if m[5] == waktu and lo <= m[1] <= hi]

if not kandidat:
    pool = [m for m in MENU_DB if m[5] == waktu]
    if pool:
        kandidat = [min(pool, key=lambda m: abs(m[1] - batas))]

return kandidat
```

def rekomendasikan_menu(target_kalori: float) -> list[dict]:
hasil = []
for waktu in MEAL_SPLIT:
kandidat = cari_kandidat(waktu, target_kalori)
if not kandidat:
continue
pilihan = random.choice(kandidat)
hasil.append({
“waktu”:   waktu,
“menu”:    pilihan[0],
“kalori”:  pilihan[1],
“protein”: pilihan[2],
“karbo”:   pilihan[3],
“lemak”:   pilihan[4],
})
return hasil

# ── Output ────────────────────────────────────────────────────

def tampilkan_hasil(nama, bmi, kat_bmi, bmr, tdee, target, ket_target, rekomendasi):
print(f”\n{SEP}”)
print(f”  HASIL ANALISIS & REKOMENDASI DIET”)
print(f”  untuk: {nama.upper()}”)
print(SEP)

```
print(f"\n  📊 ANALISIS TUBUH")
print(f"  {'BMI':<25}: {bmi}")
print(f"  {'Kategori BMI':<25}: {kat_bmi}")
print(f"  {'BMR (kalori dasar)':<25}: {bmr} kcal/hari")
print(f"  {'TDEE (kebutuhan total)':<25}: {tdee} kcal/hari")

print(f"\n  🎯 TARGET KALORI HARIAN")
print(f"  {ket_target}")
print(f"  Target: {target} kcal/hari")

print(f"\n  🍽️  REKOMENDASI MENU HARI INI")
print(f"  {'-' * 51}")

total = {"kalori": 0, "protein": 0, "karbo": 0, "lemak": 0}

for item in rekomendasi:
    print(f"\n  ⏰ {item['waktu'].upper()}")
    print(f"     Menu    : {item['menu']}")
    print(f"     Kalori  : {item['kalori']} kcal")
    print(f"     Protein : {item['protein']} g")
    print(f"     Karbo   : {item['karbo']} g")
    print(f"     Lemak   : {item['lemak']} g")
    for k in total:
        total[k] += item[k]

print(f"\n  {'-' * 51}")
print(f"  📈 TOTAL NUTRISI HARIAN")
print(f"  {'Total Kalori':<25}: {total['kalori']} kcal")
print(f"  {'Total Protein':<25}: {total['protein']} g")
print(f"  {'Total Karbohidrat':<25}: {total['karbo']} g")
print(f"  {'Total Lemak':<25}: {total['lemak']} g")

selisih = total["kalori"] - target
if abs(selisih) <= 100:
    status = "✅ Sesuai target!"
elif selisih < 0:
    status = f"⬇️  Kurang {abs(selisih):.0f} kcal dari target"
else:
    status = f"⬆️  Lebih {selisih:.0f} kcal dari target"

print(f"\n  Status: {status}")
print(f"{SEP}\n")
```

# ── Input Helper ──────────────────────────────────────────────

def input_float(prompt: str) -> float:
while True:
try:
return float(input(prompt))
except ValueError:
print(”  ⚠️  Masukkan angka yang valid.”)

def input_int(prompt: str) -> int:
while True:
try:
return int(input(prompt))
except ValueError:
print(”  ⚠️  Masukkan angka bulat yang valid.”)

def input_pilihan(prompt: str, valid: set) -> str:
while True:
val = input(prompt).strip()
if val in valid:
return val
print(f”  ⚠️  Pilihan tidak valid. Opsi: {’, ’.join(sorted(valid))}”)

# ── Program Utama ─────────────────────────────────────────────

def main():
print(SEP)
print(”   SISTEM REKOMENDASI MENU DIET BERDASARKAN KALORI”)
print(SEP)

```
while True:
    print("\n📝 MASUKKAN DATA ANDA\n")

    nama          = input("  Nama                          : ").strip()
    usia          = input_int("  Usia (tahun)                  : ")
    jenis_kelamin = input_pilihan("  Jenis Kelamin (L/P)           : ", {"l", "p", "L", "P"}).lower()
    berat         = input_float("  Berat Badan (kg)              : ")
    tinggi        = input_float("  Tinggi Badan (cm)             : ")

    print("\n  Level Aktivitas:")
    print("  1. Tidak aktif (duduk seharian)")
    print("  2. Ringan (olahraga 1-3x/minggu)")
    print("  3. Sedang (olahraga 3-5x/minggu)")
    print("  4. Aktif (olahraga 6-7x/minggu)")
    print("  5. Sangat aktif (latihan berat 2x/hari)")
    aktivitas = input_pilihan("  Pilih level aktivitas [1-5]   : ", set("12345"))

    print("\n  Tujuan Diet:")
    print("  1. Menurunkan Berat Badan")
    print("  2. Menjaga Berat Badan")
    print("  3. Menaikkan Berat Badan")
    tujuan = input_pilihan("  Pilih tujuan [1-3]            : ", set("123"))

    bmi           = hitung_bmi(berat, tinggi)
    kat_bmi       = kategori_bmi(bmi)
    bmr           = hitung_bmr(berat, tinggi, usia, jenis_kelamin)
    tdee          = hitung_tdee(bmr, aktivitas)
    target, ket   = hitung_target_kalori(tdee, tujuan)
    rekomendasi   = rekomendasikan_menu(target)

    if not rekomendasi:
        print("\n  ❌ Tidak ada menu yang sesuai.")
    else:
        tampilkan_hasil(nama, bmi, kat_bmi, bmr, tdee, target, ket, rekomendasi)

    ulang = input("  Analisis untuk orang lain? (y/n): ").strip().lower()
    if ulang != "y":
        break

print("\n  Terima kasih! Program selesai. 👋\n")
```

if **name** == “**main**”:
main()
