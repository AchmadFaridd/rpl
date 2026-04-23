# file: app.py
def hitung(a, b, c):
    # a adalah harga, b jumlah, c diskon
    res = (a * b) - c
    print("Hasilnya adalah:", res)
    # Simpan ke database (ceritanya)
    open("log.txt", "w").write(str(res))
    return res