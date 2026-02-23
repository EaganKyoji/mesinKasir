keranjang = []

while True:
    print("1. Masukkan barang")
    print("2. Tampilkan barang")
    print("3. Hapus barang")
    print("4. Ganti barang")
    print("5. Keluar")
    pilihanMenu = input("Masukkan pilihan: ")
    if not pilihanMenu.isdigit():
        print("ANGKA WOI")
        continue
    int(pilihanMenu)
    if pilihanMenu == 1:
        ulang1 = True
        while True:
            barang = input("Masukkan nama barang: ")
            keranjang.append(barang)
            konfirmasi = input("Masukkan lagi? ")
            if konfirmasi.lower() == 'n':
                break
    elif pilihanMenu == 2:
        print("DAFTAR BELANJA")
        i = 0
        panjang = len(keranjang)
        while i < panjang:
            print(f"{i+1}. {keranjang[i]}")
            i += 1
    elif pilihanMenu == 3:
        while True:
            print("DAFTAR BELANJA")
            i = 0
            panjang = len(keranjang)
            while i < panjang:
                print(f"{i+1}. {keranjang[i]}")
                i += 1
            hapus = int(input("Hapus barang yang nomor berapa?"))
            del keranjang[hapus-1]
            print("DAFTAR BELANJA")
            i = 0
            panjang = len(keranjang)
            while i < panjang:
                print(f"{i+1}. {keranjang[i]}")
                i += 1
            konfirmasi = input("Hapus lagi? ")
            if konfirmasi.lower() == 'n':
                break
    elif pilihanMenu == 4:
        while True:
            print("DAFTAR BELANJA")
            i = 0
            panjang = len(keranjang)
            while i < panjang:
                print(f"{i+1}. {keranjang[i]}")
                i += 1
            idxGanti = int(input("Ganti barang yang nomor berapa?"))
            ganti = input("Ganti barang dengan apa?")
            keranjang[idxGanti - 1] = ganti
            print("DAFTAR BELANJA")
            i = 0
            panjang = len(keranjang)
            while i < panjang:
                print(f"{i+1}. {keranjang[i]}")
                i += 1
            konfirmasi = input("Ganti lagi? ")
            if konfirmasi.lower() == 'n':
                break
    elif pilihanMenu == 5:
        break;
    else:
        print("INPUT EROR!")



        
        


