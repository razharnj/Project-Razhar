

#################################
# CAPSTONE PROJECT MODULE 2
# Razhar N.J.
# Sistem Manajemen Perpustakaan
#################################

##############################
# DATA DUMMY set
################################

#recycle = [{"ID": "BK000", "judul": "Rich Dad Poor Dad", "penulis": "Robert T. Kiyosaki", "kategori": "Pengembangan Diri", "tahun terbit": 2000, "stok": 6}]

books = [
    {
        "ID": "BK001",
        "judul": "A Brief History of Time",
        "penulis": "Stephen Hawking",
        "kategori": "Sains",
        "tahun terbit": 1988,
        "stok": 6
    },
    {
        "ID": "BK002",
        "judul": "A Nation in Waiting: Indonesia's Search for Stability",
        "penulis": "Adam Schwarz",
        "kategori": "Politik",
        "tahun terbit": 1999,
        "stok": 5
    },
    {
        "ID": "BK003",
        "judul": "Reformasi: The Struggle for Power in Post-Soeharto Indonesia",
        "penulis": "Kevin O'Rourke",
        "kategori": "Politik",
        "tahun terbit": 2002,
        "stok": 3
    },
    {
        "ID": "BK004",
        "judul": "Pyramid of Sacrifice: Political Ethics and Social Change",
        "penulis": "Peter L. Berger",
        "kategori": "Sosiologi",
        "tahun terbit": 1974,
        "stok": 2
    },
    {
        "ID": "BK005",
        "judul": "Special Forces: A Guided Tour of U.S. Army Special Forces",
        "penulis": "Tom Clancy",
        "kategori": "Non Fiksi",
        "tahun terbit": 2001,
        "stok": 4
    },
    {
        "ID": "BK006",
        "judul": "The History of the Ancient World",
        "penulis": "Susan Wise Bauer",
        "kategori": "Sejarah",
        "tahun terbit": 2007,
        "stok": 6
    },
    {
        "ID": "BK007",
        "judul": "Harry Potter and the Deathly Hallows",
        "penulis": "J.K. Rowling",
        "kategori": "Novel",
        "tahun terbit": 2007,
        "stok": 10
    },
    {
        "ID": "BK008",
        "judul": "The Universe in a Nutshell",
        "penulis": "Stephen Hawking",
        "kategori": "Sains",
        "tahun terbit": 2001,
        "stok": 3
    },
    {
        "ID": "BK009",
        "judul": "Harry Potter and the Philosopher's Stone",
        "penulis": "J.K. Rowling",
        "kategori": "Novel",
        "tahun terbit": 1997,
        "stok": 3
    }
]

recycle = [
    {
        "ID": "BK900", 
        "judul": "Rich Dad Poor Dad", 
        "penulis": "Robert T. Kiyosaki", 
        "kategori": "Pengembangan Diri", 
        "tahun terbit": 2000,
        "stok": 6
    },
    {
        "ID": "BK901",
        "judul": "Laskar Pelangi",
        "penulis": "Andrea Hirata",
        "kategori": "Novel",
        "tahun terbit": 2005,
        "stok": 7
    },
    {
        "ID": "BK902",
        "judul": "Bumi Manusia",
        "penulis": "Pramoedya A. Toer",
        "kategori": "Sejarah",
        "tahun terbit": 1980,
        "stok": 4
    },
    {
        "ID": "BK903",
        "judul": "Negeri 5 Menara",
        "penulis": "Ahmad Fuadi",
        "kategori": "Novel",
        "tahun terbit": 2009,
        "stok": 6
    },
    {
        "ID": "BK904",
        "judul": "Atomic Habits",
        "penulis": "James Clear",
        "kategori": "Pengembangan Diri",
        "tahun terbit": 2018,
        "stok": 5
    },
    {
        "ID": "BK905",
        "judul": "Python Crash Course",
        "penulis": "Eric Matthes",
        "kategori": "Teknologi",
        "tahun terbit": 2019,
        "stok": 3
    }
]

#######################################################
# LIST def Function untuk fitur tambahan dan function helper
#####################################################

#   Def Function helper =========================================== 

# def tampilkan_data_a(data):
#         print("=" * 150)
#         print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
#         print("=" * 150)
#         print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
#         print("=" * 150)

# def tampilkan_data_b(data):
#         print("=" * 130)
#         print(f"| {'ID':<8} | {'Judul':<30} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
#         print("=" * 130)
#         for buku in data:
#             print(f"| {buku['ID']:<8} | {buku['judul'][:30]:<30} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
#         print("=" * 130)



#   MENU RESTORE/RECYCLE BIN (Fitur tambahan) ================================================
def restore_menu():             #jangan lupa untuk pasang menu ini/ sambung menu ini ke MAIN MENU di akhir kode!!!
    while True:
        print("\n" + "=" * 60)
        print("                MENU RESTORE BUKU PERPUSTAKAAN")     #jarak whitespace 15spasi
        print("=" * 60)
        print("1. Tampilkan seluruh data buku yang dihapus")
        print("2. Restore data buku berdasarkan ID")
        print("3. Hapus permanen data buku berdasarkan ID")
        print("4. Hapus permanen semua data buku")
        print("5. Kembali ke Main Menu")

        pilihan = input("Masukkan pilihan menu (1-4): ").strip()

        if pilihan == "1":
            if len(recycle) == 0:
                print("\nTidak ada data buku yang bisa dikembalikan.")      ## fungsi ini untuk notifikasi bila tak ada data (validasi)
            else:
                print("\nDaftar seluruh buku yang sudah dihapus")
                print("=" * 150)
                print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                print("=" * 150)
                for buku in recycle:
                    print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                print("=" * 150)
        
        elif pilihan == "2":
            if len(recycle) == 0:
                print("\nTidak ada data buku yang bisa dikembalikan.")      ## fungsi ini untuk notifikasi bila tak ada data
            else:
                cari_id = input("Masukkan ID buku yang ingin dikembalikan: ").strip().upper()
                ditemukan = False

                for buku in recycle:
                    if buku["ID"] == cari_id:
                        ditemukan = True
                        recycle.remove(buku)                # Hapus dari recycle bin
                        books.append(buku)                  # masuk ke tabel data utama
                        print("=" * 150)
                        print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                        print("=" * 150)
                        print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                        print("=" * 150)
                        print("\nData buku sudah dikembalikan")
                        break
                if not ditemukan:
                    print(f"\nData dengan ID {cari_id} tidak ditemukan.")

        elif pilihan == "3":
            
            if len(recycle) == 0:
                print("\nTidak ada data buku yang bisa dihapus.")
            else:
                cari_id = input("Masukkan ID buku yang ingin dihapus secara permanen: ").strip().upper()
                ditemukan = False

                for buku in recycle:
                    if buku["ID"] == cari_id:
                        ditemukan = True
                        recycle.remove(buku)                # Hapus dari recycle bin
                                        
                        print("=" * 150)
                        print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                        print("=" * 150)
                        print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                        print("=" * 150)
                        print("\nData buku sudah dihapus secara permanen")
                        break
                if not ditemukan:
                    print(f"\nData dengan ID {cari_id} tidak ditemukan.")
        
        elif pilihan == "4":
            #nanti diisi dgn kode hapus semua tabel recycle
            if len(recycle) == 0:
                print("\nTidak ada data buku yang bisa dihapus.")
            else:
                konfirmasi = input("Apakah Anda yakin ingin menghapus semua data buku di recycle bin secara permanen? (Y/N): ").strip().upper()
                if konfirmasi == "Y":
                    recycle.clear()
                    print("\nSemua data buku sudah dihapus secara permanen.")
                else:
                    print("\nKembali ke Menu Restore.")

        elif pilihan == "5":
            break

        else:
            print("\nPilihan tidak valid. Silakan pilih 1-5")
                        


########################################
# CRUD MENU atau sub menu, urutan READ dulu trus C-U-D (RCUD)
###########################################
# READ MENU =====================
def read_menu():
    while True:
        print("\n" + "=" * 60)
        print("                READ MENU PERPUSTAKAAN")     #jarak whitespace 15spasi
        print("=" * 60)
        print("1. Tampilkan seluruh data buku")
        print("2. Tampilkan data buku berdasarkan ID")
        print("3. Tampilkan data buku berdasarkan judul")           ## fitur tambahan untuk READ
        print("4. Tampilkan data buku berdasarkan nama penulis")    ## fitur tambahan untuk READ
        print("5. Kembali ke Main Menu")

        pilihan = input("Masukkan pilihan menu (1-5): ").strip()

        if pilihan == "1":
            if len(books) == 0:
                print("\nData buku masih kosong.")      ## fungsi ini untuk notifikasi bila tak ada data (validasi)
            else:
                print("\nDaftar Seluruh Buku")
                # tampilkan_data_b(books)
                print("=" * 150)
                print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                print("=" * 150)
                for buku in books:
                    print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                print("=" * 150)

                #fitur jumlah judul dan jumlah buku                 FITUR TAMBAHAN utk menampilkan jumlah total bdasar judul dan stok
                jumlah_judul = len(books)
                total_stok = sum(book["stok"] for book in books)

                print(f"Jumlah judul buku: {jumlah_judul} judul")
                print(f"Total stok buku: {total_stok} buku")
                
        elif pilihan == "2":
            if len(books) == 0:
                print("\nData buku masih kosong.")      ## fungsi ini untuk notifikasi bila tak ada data
            else:
                cari_id = input("Masukkan ID buku yang ingin dicari: ").strip().upper()         #strip dan upper mencegah whitespace dan meng-KAPITAL huruf
                ditemukan = False

                for buku in books:
                    if buku["ID"] == cari_id:
                        ditemukan = True
                        print("\nData Buku Ditemukan")
                        # masukkan fungsi helper di sini
                        print("=" * 150)
                        print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                        print("=" * 150)
                        print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                        print("=" * 150)
                        break

                if not ditemukan:
                    print(f"\nData dengan ID {cari_id} tidak ditemukan.")

        elif pilihan == "3":        ## fitur tambahan mencari sebagian judul pada READ
            if len(books) == 0:
                print("\nData buku masih kosong.")
            else:
                cari_judul = input("Masukkan judul buku yang ingin dicari: ").strip().upper()
                ditemukan = False

                print("\nData Buku Ditemukan")
                print("=" * 150)
                print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                print("=" * 150)
                for buku in books:
                    if cari_judul in buku["judul"].strip().upper():
                        ditemukan = True
                        print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                print("=" * 150)
                
                # kode lama, hanya menampilkan limit 1 buku pertama di index
                # for buku in books:
                #     if cari_judul in buku["judul"].strip().upper():
                #         ditemukan = True
                #         print("\nData Buku Ditemukan")
                #         print("=" * 150)
                #         print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                #         print("=" * 150)
                #         print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                #         print("=" * 150)
                #         break

                if not ditemukan:
                    print(f"\nData dengan judul {cari_judul} tidak ditemukan.")

        elif pilihan == "4":        ## fitur tambahan mencari nama penulis pada READ, note: putar posisi kolom judul dan penulis
            if len(books) == 0:
                print("\nData buku masih kosong.")
            else:
                cari_penulis = input("Masukkan nama penulis buku yang ingin dicari: ").strip().upper()
                ditemukan = False
                print("\nData Buku Ditemukan")
                print("=" * 150)
                # print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                print(f"| {'ID':<8} | {'Penulis':<25} | {'Judul':<50} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                print("=" * 150)
                for buku in books:
                    if cari_penulis in buku["penulis"].strip().upper():
                        ditemukan = True
                        # print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                        print(f"| {buku['ID']:<8} | {buku['penulis'][:25]:<25} | {buku['judul'][:50]:<50}| {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                print("=" * 150)

                # for buku in books:
                #     if cari_penulis in buku["penulis"].strip().upper():
                #         ditemukan = True
                #         print("\nData Buku Ditemukan")
                #         print("=" * 150)
                #         print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                #         print("=" * 150)
                #         for buku in books:
                #             print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
                #         print("=" * 150)
                        # break

                if not ditemukan:
                    print(f"\nData dengan nama penulis {cari_penulis} tidak ditemukan.")

        elif pilihan == "5":
            break

        else:
            print("\nPilihan tidak ada. Silakan pilih 1-5.")

# CREATE MENU =========================
def create_menu():
    while True:
        print("\n" + "=" * 60)
        print("               CREATE MENU PERPUSTAKAAN")        # jarak whitespace 15space
        print("=" * 60)
        print("1. Tambah data buku baru")
        print("2. Kembali ke Main Menu")

        pilihan = input("Masukkan pilihan menu (1-2): ").strip()

        if pilihan == "1":
            print("\nMasukkan data buku baru")

            id_buku = input("Masukkan ID buku: ").strip().upper()           
                                                                        #fungsi validasi, "strip()" menghilangkan spasi
            if id_buku == "":                                      #fungsi validasi mencegah input kosong #makanya di sini hanya "" tanpa spasi di tengah krn sdh pk strip
                print("ID buku tidak boleh kosong.")                        
                continue

            id_sudah_ada = False
            for buku in books:
                if buku["ID"] == id_buku:
                    id_sudah_ada = True
                    break

            if id_sudah_ada:
                print(f"ID {id_buku} sudah digunakan. Gunakan ID lain.")
                continue

            # judul = input("Masukkan judul buku: ").strip().title()
            judul = input("Masukkan judul buku: ").strip()              #fungsi validasi, "strip()" menghilangkan spasi
            if judul == "":                                             #makanya di sini hanya "" tanpa spasi di tengah krn sdh pk strip
                print("Judul buku tidak boleh kosong.")
                continue

            # penulis = input("Masukkan penulis buku: ").strip().title()
            penulis = input("Masukkan nama penulis: ").strip()
            if penulis == "":
                print("Nama penulis tidak boleh kosong.")
                continue

            kategori = input("Masukkan kategori buku: ").strip()
            if kategori == "":
                print("Kategori buku tidak boleh kosong.")
                continue

            while True:
                tahun_terbit = input("Masukkan tahun terbit: ").strip()
                if tahun_terbit.isdigit():
                    tahun_terbit = int(tahun_terbit)
                    break
                else:
                    print("Tahun terbit harus berupa angka.")

            while True:
                stok = input("Masukkan stok buku: ").strip()
                if stok.isdigit():
                    stok = int(stok)
                    break
                else:
                    print("Stok harus berupa angka.")

            print("\nData yang akan ditambahkan:")
            print("=" * 150)
            print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
            print("=" * 150)
            print(f"| {id_buku:<8} | {judul[:50]:<50} | {penulis[:25]:<25} | {kategori[:20]:<20} | {str(tahun_terbit):<13} | {str(stok):<4} |")
            print("=" * 150)

            konfirmasi = input("Apakah data ingin disimpan? (Y/N): ").strip().upper()

            if konfirmasi == "Y":
                books.append({
                    "ID": id_buku,
                    "judul": judul,
                    "penulis": penulis,
                    "kategori": kategori,
                    "tahun terbit": tahun_terbit,
                    "stok": stok
                })
                print(f"\nData buku dengan ID {id_buku} berhasil ditambahkan.")
            else:
                print("\nPenambahan data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("\nPilihan tidak valid. Silakan pilih 1-2.")

# UPDATE menu ==============================

def update_menu():
    while True:
        print("\n" + "=" * 60)
        print("               UPDATE MENU PERPUSTAKAAN")            # 15 whitespace
        print("=" * 60)
        print("1. Ubah data buku")
        print("2. Kembali ke Main Menu")

        pilihan = input("Masukkan pilihan menu (1-2): ").strip()

        if pilihan == "1":
            if len(books) == 0:
                print("\nData buku masih kosong, tidak ada data yang bisa diupdate.")
                continue

            print("\nDaftar Buku Saat Ini")
            print("=" * 150)
            print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
            print("=" * 150)
            for buku in books:
                print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
            print("=" * 150)

            id_update = input("Masukkan ID buku yang ingin diupdate: ").strip().upper()

            # cari buku berdasarkan value ID
            buku_ditemukan = None                   
            for buku in books:                      # loop cari buku
                if buku["ID"] == id_update:
                    buku_ditemukan = buku
                    break

            if buku_ditemukan is None:              # validasi bila buku tdk ditemukan
            # if buku_ditemukan == None: 
                print(f"\nData dengan ID {id_update} tidak ditemukan.")
                continue

            print("\nData yang dipilih:")
            print("=" * 150)
            print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
            print("=" * 150)
            print(f"| {buku_ditemukan['ID']:<8} | {buku_ditemukan['judul'][:50]:<50} | {buku_ditemukan['penulis'][:25]:<25} | {buku_ditemukan['kategori'][:20]:<20} | {str(buku_ditemukan['tahun terbit']):<13} | {str(buku_ditemukan['stok']):<4} |")
            print("=" * 150)

            lanjut_update = input("Apakah Anda ingin melanjutkan update data ini? (Y/N): ").strip().upper()

            if lanjut_update != "Y":
                print("Update data dibatalkan.")
                continue

            while True:
                print("\nPilih kolom yang ingin diupdate:")
                print("1. Judul")
                print("2. Penulis")
                print("3. Kategori")
                print("4. Tahun Terbit")
                print("5. Stok")
                print("6. Selesai update")

                pilih_kolom = input("Masukkan pilihan (1-6): ").strip()

                if pilih_kolom == "1":
                    nilai_baru = input("Masukkan judul baru: ").strip()
                    if nilai_baru == "":
                        print("Judul tidak boleh kosong.")

                    else:
                        konfirmasi = input(f"Ubah judul dari '{buku_ditemukan['judul']}' menjadi '{nilai_baru}'? (Y/N): ").strip().upper()
                        if konfirmasi == "Y":
                            buku_ditemukan["judul"] = nilai_baru
                            print("Judul berhasil diupdate.")
                        else:
                            print("Update judul dibatalkan.")

                elif pilih_kolom == "2":
                    nilai_baru = input("Masukkan penulis baru: ").strip()
                    if nilai_baru == "":
                        print("Penulis tidak boleh kosong.")

                    else:
                        konfirmasi = input(f"Ubah penulis dari '{buku_ditemukan['penulis']}' menjadi '{nilai_baru}'? (Y/N): ").strip().upper()
                        if konfirmasi == "Y":
                            buku_ditemukan["penulis"] = nilai_baru
                            print("Penulis berhasil diupdate.")
                        else:
                            print("Update penulis dibatalkan.")

                elif pilih_kolom == "3":
                    nilai_baru = input("Masukkan kategori baru: ").strip()
                    if nilai_baru == "":
                        print("Kategori tidak boleh kosong.")

                    else:
                        konfirmasi = input(f"Ubah kategori dari '{buku_ditemukan['kategori']}' menjadi '{nilai_baru}'? (Y/N): ").strip().upper()

                        if konfirmasi == "Y":
                            buku_ditemukan["kategori"] = nilai_baru
                            print("Kategori berhasil diupdate.")
                        else:
                            print("Update kategori dibatalkan.")

                elif pilih_kolom == "4":
                    nilai_baru = input("Masukkan tahun terbit baru: ").strip()
                    if nilai_baru.isdigit():
                        nilai_baru = int(nilai_baru)
                        konfirmasi = input(f"Ubah tahun terbit dari '{buku_ditemukan['tahun terbit']}' menjadi '{nilai_baru}'? (Y/N): ").strip().upper()
                        if konfirmasi == "Y":
                            buku_ditemukan["tahun terbit"] = nilai_baru
                            print("Tahun terbit berhasil diupdate.")
                        else:
                            print("Update tahun terbit dibatalkan.")
                    else:
                        print("Tahun terbit harus berupa angka.")

                elif pilih_kolom == "5":
                    nilai_baru = input("Masukkan stok baru: ").strip()
                    if nilai_baru.isdigit():
                        nilai_baru = int(nilai_baru)
                        konfirmasi = input(f"Ubah stok dari '{buku_ditemukan['stok']}' menjadi '{nilai_baru}'? (Y/N): ").strip().upper()
                        if konfirmasi == "Y":
                            buku_ditemukan["stok"] = nilai_baru
                            print("Stok berhasil diupdate.")
                        else:
                            print("Update stok dibatalkan.")
                    else:
                        print("Stok harus berupa angka.")

                elif pilih_kolom == "6":
                    print("\nUpdate selesai.")
                    print("Data terbaru:")
                    print("=" * 150)
                    print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
                    print("=" * 150)
                    print(f"| {buku_ditemukan['ID']:<8} | {buku_ditemukan['judul'][:50]:<50} | {buku_ditemukan['penulis'][:25]:<25} | {buku_ditemukan['kategori'][:20]:<20} | {str(buku_ditemukan['tahun terbit']):<13} | {str(buku_ditemukan['stok']):<4} |")
                    print("=" * 150)
                    break

                else:
                    print("Pilihan kolom tidak ada.")

        elif pilihan == "2":
            break

        else:
            print("\nPilihan tidak ada. Silakan pilih 1-2.")


# DELETE MENU ====================================

def delete_menu():
    while True:
        print("\n" + "=" * 60)
        print("               DELETE MENU PERPUSTAKAAN")
        print("=" * 60)
        print("1. Hapus data buku")
        print("2. Kembali ke Main Menu")

        pilihan = input("Masukkan pilihan menu (1-2): ").strip()

        if pilihan == "1":
            if len(books) == 0:
                print("\nData buku masih kosong, tidak ada data yang bisa dihapus.")
                continue

            print("\nDaftar Buku Saat Ini")
            print("=" * 150)
            print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
            print("=" * 150)
            for buku in books:
                print(f"| {buku['ID']:<8} | {buku['judul'][:50]:<50} | {buku['penulis'][:25]:<25} | {buku['kategori'][:20]:<20} | {str(buku['tahun terbit']):<13} | {str(buku['stok']):<4} |")
            print("=" * 150)

            id_hapus = input("Masukkan ID buku yang ingin dihapus: ").strip().upper()

            # Cari buku berdasarkan value ID
            buku_ditemukan = None
            for buku in books:
                if buku["ID"] == id_hapus:
                    buku_ditemukan = buku
                    break

            if buku_ditemukan is None:
                print(f"\nData dengan ID {id_hapus} tidak ditemukan.")
                continue

            print("\nData yang akan dihapus:")
            print("=" * 150)
            print(f"| {'ID':<8} | {'Judul':<50} | {'Penulis':<25} | {'Kategori':<20} | {'Tahun Terbit':<13} | {'Stok':<4} |")
            print("=" * 150)
            print(f"| {buku_ditemukan['ID']:<8} | {buku_ditemukan['judul'][:50]:<50} | {buku_ditemukan['penulis'][:25]:<25} | {buku_ditemukan['kategori'][:20]:<20} | {str(buku_ditemukan['tahun terbit']):<13} | {str(buku_ditemukan['stok']):<4} |")
            print("=" * 150)

            konfirmasi = input("Apakah Anda yakin ingin menghapus data ini? (Y/N): ").strip().upper()

            if konfirmasi == "Y":
                books.remove(buku_ditemukan)        #hapus buku
                #fitur recycle bin, memasukkan buku yang dihapus ke tabel recycle (pindah dari database ke recycle bin)
                recycle.append(buku_ditemukan)

                print(f"\nData buku dengan ID {id_hapus} berhasil dihapus.")    #hasil output stlh eksekusi

            else:
                print("\nPenghapusan data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("\nPilihan tidak valid. Silakan pilih 1-2.")


##########################################
# MAIN MENU ==============================
##########################################
def main_menu():
    while True:
        print("\n" + "=" * 60)
        print("         SISTEM MANAJEMEN BUKU PERPUSTAKAAN")
        print("=" * 60)
        print("1. Read Menu")
        print("2. Create Menu")
        print("3. Update Menu")
        print("4. Delete Menu")
        print("5. Restore Menu")
        print("6. Exit Program")

        pilihan = input("Masukkan pilihan menu (1-6): ").strip()

        if pilihan == "1":
            read_menu()
        elif pilihan == "2":
            create_menu()
        elif pilihan == "3":
            update_menu()
        elif pilihan == "4":
            delete_menu()
        elif pilihan == "5":
            restore_menu()
        elif pilihan == "6":
            keluar = input("Apakah Anda yakin ingin keluar dari program? (Y/N): ").strip().upper()
            if keluar == "Y":
                print("\nProgram dihentikan...")
                break
            else:
                print("\nKembali ke Main Menu.")
        else:
            print("\nPilihan tidak ada. Silakan pilih 1-6.")

# INISIASI program / memanggil program (JANGAN DIHAPUS)
main_menu()


################################################################