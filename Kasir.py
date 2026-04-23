def hitung_promo_ongkir(total_belanja, ongkir) :
    if total_belanja >= 400000:
        potongan_ongkir = ongkir
        print(f" Gratis ongkir 100% (hemat Rp{ongkir})")

    elif total_belanja >= 250000:
        potongan_ongkir = int(ongkir * 0.75)
        print(f"potongan ongkir 75% (hemat Rp{potongan_ongkir})")

    elif total_belanja>= 150000:
        potongan_ongkir = int(ongkir * 0.5)
        print(f"potongan ongkir 50% (hemat Rp{potongan_ongkir})")

    else:
        potongan_ongkir = 0
        print("Tidak ada potongan ongkir")
    return potongan_ongkir

def hitung_cashback(total_belanja, status_mempberpremium, hari):
    if total_belanja >= 300000:
        cashback = total_belanja * 0.10
        print(f"Cachback 10% = Rp{int(cashback)}")
    elif total_belanja >= 200000:
        cashback = total_belanja * 0.07
        print(f"Cashback 7% = Rp{int(cashback)}")
    elif total_belanja >= 100000:
        cashback = total_belanja * 0.05
        print(f"Cashback 5% = Rp{int(cashback)}")
    else:
        cashback = 0
        print("Tidak ada cashback")

    tambahan = 0
    if status_mempberpremium:
        tambahan += 0.05
        print("Member premium tambahan cashback 5%")
    if hari.lower() == "sabtu":
        tambahan += 0.03
        print("Hari Sabtu tambahan cashback 3%")

    if tambahan > 0:
        cashback += total_belanja * tambahan
        print(f"Tambahan cashback = Rp{int(total_belanja * tambahan)}")

    maks_cashback = total_belanja * 0.15
    if cashback > maks_cashback:
        cashback = maks_cashback
        print(f"Cashback melebihi 15%, dibatasi menjadi Rp{int(cashback)}")

    return int(cashback)

========== LOOPING UTAMA ==========
print("=" * 50)
print(" APLIKASI KASIR MANGKASIR")
print(" Promo Ongkir & Cashback")
print("=" * 50)

while True:
    print("\n---Transaksi Baru---")
    try:
        total_belanja = int(input("Total belanja (Rp): "))
        ongkir = int(input("Biaya ongkir (Rp:) "))
        status_member = input("Status memeber premium (True/False): ").lower() =
= "true"
        hari = input("Hari transaksi: ").capitalize()
    except ValueError:
        print("Input tidak valid, coba lagi!")
        continue


print("\n" + "=" * 40)
print("RINCIAN PROMO")
print("-" * 40)

potongan_ongkir = hitung_promo_ongkir(total_belanja, ongkir)
cashback = hitung_cashback(total_belanja, status_member, hari)

print("-" * 40)
print("TOTAL YANG HARUS DIBAYAR")
print(f"Total belanja       : Rp{total_belanja:,}")
print(f"Ongkir awal         : Rp{ongkir:,}")
print(f"Potongan ongkir     : Rp{potongan_ongkir:,}")
print(f"Cashback            : Rp{cashback:,}")
print(f"------------------------------------------------")
total_bayar = total_belanja + ongkir - potongan_ongkir - cashback
print(f"TOTAL BAYAR         : Rp{total_bayar:,}")
print("=" * 50)


#Opsi lanjut atau berhenti
lanjut = input("\n Transaksi lagi? (y/n): ").lower()
if lanjut !='y' :
    print("\nTerima kasih telah menggunakan MangKasir!")
    break 