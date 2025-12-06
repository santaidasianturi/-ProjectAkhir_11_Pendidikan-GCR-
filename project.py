kelas_gcr = {} 
siswa_terdaftar = set() 

SEMESTER = ("Semester 1", "Semester 2")

LOGIN_DOSEN = {"dosen1": "123",
               "dosen2": "12345",
               "dosen3": "aej8",
               "dosen4": "436hn"}

LOGIN_MHS = {} 

def menu_dosen():
    print("\n===== MENU DOSEN =====")
    print("1. Buat Kelas Baru")
    print("2. Kelola Kelas") 
    print("3. Kelola Anggota Kelas")
    print("4. Kelola Tugas (Buat Tugas Baru)")
    print("5. Kelola Penilaian")
    print("6. Lihat Semua Kelas & Anggota")
    print("7. Logout")


def buat_kelas():
    print("\n--- PEMBUATAN KELAS ---")

    print("Pilih Semester:")
    for i, s in enumerate(SEMESTER, start=1):
        print(f"{i}. {s}")

    try:
        pilih = int(input("Semester (1/2): "))
        if pilih not in [1, 2]:
            print("Semester tidak valid.")
            return
    except ValueError:
        print("Harus angka.")
        return

    semester_dipilih = SEMESTER[pilih - 1]

    kode = input("Masukkan kode kelas: ").upper()
    nama = input("Masukkan nama kelas: ")
    mapel = input("Masukkan mata pelajaran: ")

    if kode in kelas_gcr:
        print("Kode kelas sudah ada.")
        return

    kelas_gcr[kode] = {
        "nama": nama,
        "mapel": mapel,
        "semester": semester_dipilih,
        "anggota": set(),
        "tugas": [],
        "nilai": {}
    }

    print(f"Kelas {kode} - {nama} berhasil dibuat untuk {semester_dipilih}!")


def kelola_kelas_crud():
    print("\n--- KELOLA KELAS ---")
    print("1. Ubah Nama/Mapel Kelas")
    print("2. Hapus Kelas")
    pilih = input("Pilih aksi: ")

    if pilih == "1":
        ubah_kelas()
    elif pilih == "2":
        hapus_kelas()
    else:
        print("Pilihan tidak valid.")


def ubah_kelas():
    kode = input("Masukkan kode kelas yang ingin diubah: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    print(f"\nUbah Kelas: {kelas_gcr[kode]['nama']} ({kelas_gcr[kode]['mapel']})")
    nama_baru = input("Masukkan Nama Kelas Baru (kosongkan jika tidak diubah): ")
    mapel_baru = input("Masukkan Mapel Kelas Baru (kosongkan jika tidak diubah): ")

    if nama_baru:
        kelas_gcr[kode]["nama"] = nama_baru
    if mapel_baru:
        kelas_gcr[kode]["mapel"] = mapel_baru

    print(f"Kelas {kode} berhasil diperbarui.")


def hapus_kelas():
    kode = input("Masukkan kode kelas yang ingin dihapus: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    konfirmasi = input(f"Yakin ingin menghapus kelas {kelas_gcr[kode]['nama']} ({kode})? (ya/tidak): ").lower()
    if konfirmasi == "ya":
        del kelas_gcr[kode]
        print(f"Kelas {kode} berhasil dihapus.")
    else:
        print("Pembatalan penghapusan kelas.")


def kelola_anggota_kelas():
    print("\n--- KELOLA ANGGOTA ---")
    print("1. Tambah Siswa ke Kelas")
    print("2. Hapus Siswa dari Kelas")
    pilih = input("Pilih aksi: ")

    if pilih == "1":
        tambah_siswa_ke_kelas()
    elif pilih == "2":
        hapus_siswa_dari_kelas()
    else:
        print("Pilihan tidak valid.")


def tambah_siswa_ke_kelas():
    kode = input("Masukkan kode kelas: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    nama = input("Masukkan nama siswa: ")
    kelas_gcr[kode]["anggota"].add(nama)
    siswa_terdaftar.add(nama)
    print(f"{nama} berhasil ditambahkan ke kelas {kelas_gcr[kode]['nama']}.")


def hapus_siswa_dari_kelas():
    kode = input("Masukkan kode kelas: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    nama = input("Masukkan nama siswa yang ingin dihapus: ")
    if nama in kelas_gcr[kode]["anggota"]:
        kelas_gcr[kode]["anggota"].remove(nama)
        if nama in kelas_gcr[kode]["nilai"]:
            del kelas_gcr[kode]["nilai"][nama]
        print(f"{nama} berhasil dihapus dari kelas {kelas_gcr[kode]['nama']}.")
    else:
        print("Siswa tidak terdaftar dalam kelas ini.")


def buat_tugas():
    kode = input("Masukkan kode kelas: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    judul = input("Judul tugas: ")
    desk = input("Deskripsi tugas: ")

    kelas_gcr[kode]["tugas"].append({
        "judul": judul,
        "deskripsi": desk
    })

    print("Tugas berhasil ditambahkan!")


def kelola_penilaian():
    print("\n--- KELOLA PENILAIAN ---")
    print("1. Beri Nilai Siswa")
    print("2. Lihat Semua Nilai Kelas")
    print("3. Hitung Nilai Rata-Rata Kelas")
    pilih = input("Pilih aksi: ")

    if pilih == "1":
        beri_nilai()
    elif pilih == "2":
        lihat_semua_nilai()
    elif pilih == "3":
        hitung_nilai_rata_rata_kelas()
    else:
        print("Pilihan tidak valid.")


def beri_nilai():
    kode = input("Masukkan kode kelas: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    nama = input("Nama siswa: ")
    if nama not in kelas_gcr[kode]["anggota"]:
        print("Siswa tidak terdaftar dalam kelas.")
        return

    while True:
        nilai = input("Masukkan nilai siswa (0-100): ")

        if not nilai.replace(".", "", 1).isdigit():
            print("Nilai tidak boleh kurang dari 0!")
            continue

        nilai = float(nilai)

        if nilai < 0:
            print("Nilai tidak boleh kurang dari 0!")
        elif nilai > 100:
            print("Nilai tidak boleh lebih dari 100!")
        else:
            break  
    kelas_gcr[kode]["nilai"][nama] = nilai
    print(f"Nilai {nama} ({nilai}) berhasil disimpan/diperbarui.")


def lihat_semua_kelas_dan_anggota():
    print("\n===== DAFTAR KELAS & ANGGOTA =====")
    if not kelas_gcr:
        print("Belum ada kelas.")
        return

    for kode, data in kelas_gcr.items():
        print(f"\n--- {kode} | {data['nama']} | Mapel: {data['mapel']} | Semester: {data['semester']} ---")
        if not data["anggota"]:
            print("  (Belum ada anggota)")
        else:
            print("  Anggota:")
            for anggota in data["anggota"]:
                print(f"  - {anggota}")


def hitung_nilai_rata_rata_kelas():
    kode = input("Masukkan kode kelas: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    nilai_kelas = kelas_gcr[kode]["nilai"]
    if not nilai_kelas:
        print("Belum ada nilai siswa di kelas ini.")
        return

    total_nilai = sum(nilai_kelas.values())
    rata_rata = total_nilai / len(nilai_kelas)
    print(f"Nilai rata-rata kelas adalah: {rata_rata:.2f}")


def lihat_semua_nilai():
    print("\n===== NILAI SEMUA KELAS =====")
    if not kelas_gcr:
        print("Belum ada kelas.")
        return

    for kode, data in kelas_gcr.items():
        print(f"\nKelas: {data['nama']} | Mapel: {data['mapel']}")
        if not data["nilai"]:
            print("   (Belum ada nilai)")
        else:
            for siswa, nilai in data["nilai"].items():
                print(f"   {siswa} : {nilai}")


def menu_mahasiswa():
    print("\n===== MENU MAHASISWA =====")
    print("1. Join Kelas")
    print("2. Tinggalkan Kelas")
    print("3. Lihat Kelas Saya & Tugas")
    print("4. Kirim Tugas (simulasi)")
    print("5. Logout")


def join_kelas(nama):
    kode = input("Masukkan kode kelas: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    if nama in kelas_gcr[kode]["anggota"]:
        print("Anda sudah menjadi anggota kelas ini.")
        return

    kelas_gcr[kode]["anggota"].add(nama)
    siswa_terdaftar.add(nama)
    print(f"{nama} berhasil masuk kelas {kelas_gcr[kode]['nama']}")


def tinggalkan_kelas(nama):
    kode = input("Masukkan kode kelas yang ingin ditinggalkan: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ada.")
        return

    if nama not in kelas_gcr[kode]["anggota"]:
        print("Anda bukan anggota kelas ini.")
        return

    kelas_gcr[kode]["anggota"].remove(nama)
    print(f"Anda berhasil keluar dari kelas {kelas_gcr[kode]['nama']}.")


def lihat_kelas_saya_dan_tugas(nama):
    print("\n===== KELAS YANG DIIKUTI =====")
    found = False

    for kode, data in kelas_gcr.items():
        if nama in data["anggota"]:
            print(f"\n--- {kode} | {data['nama']} | Mapel: {data['mapel']} | Semester: {data['semester']} ---")
            found = True

            print("  Anggota Kelas:")
            for anggota in data["anggota"]:
                print(f"  - {anggota}")

            print("  Daftar Tugas:")
            if not data["tugas"]:
                print("  (Belum ada tugas)")
            else:
                for t in data["tugas"]:
                    print(f"  - {t['judul']}: {t['deskripsi']}")

    if not found:
        print("Belum ikut kelas apapun.")


def kirim_tugas(nama):
    kode = input("Masukkan kode kelas: ").upper()
    if kode not in kelas_gcr:
        print("Kelas tidak ditemukan.")
        return

    if nama not in kelas_gcr[kode]["anggota"]:
        print("Anda bukan anggota kelas.")
        return

    print("Tugas berhasil dikirim! (simulasi)")


while True:
    print("\n===== MENU UTAMA =====")
    print("1. Login sebagai DOSEN")
    print("2. Login sebagai MAHASISWA")
    print("3. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        user = input("Username Dosen: ")
        pw = input("Password Dosen: ")
        
        if user in LOGIN_DOSEN and LOGIN_DOSEN[user] == pw:
            print("Login Dosen Berhasil!")
            while True:
                menu_dosen()
                p = input("Pilih menu: ")

                if p == "1": buat_kelas()
                elif p == "2": kelola_kelas_crud()
                elif p == "3": kelola_anggota_kelas()
                elif p == "4": buat_tugas()
                elif p == "5": kelola_penilaian()
                elif p == "6": lihat_semua_kelas_dan_anggota()
                elif p == "7": break
                else: print("Pilihan tidak valid.")
        else:
            print("Username atau Password salah.")

    elif pilih == "2":
        nama_mahasiswa = input("Masukkan nama Anda (untuk login): ")

        if not nama_mahasiswa:
            print("Nama tidak boleh kosong.")
            continue
            
        print(f"Selamat Datang, {nama_mahasiswa}!")

        while True:
            menu_mahasiswa()
            p = input("Pilih menu: ")

            if p == "1": join_kelas(nama_mahasiswa)
            elif p == "2": tinggalkan_kelas(nama_mahasiswa)
            elif p == "3": lihat_kelas_saya_dan_tugas(nama_mahasiswa)
            elif p == "4": kirim_tugas(nama_mahasiswa)
            elif p == "5": break
            else: print("Pilihan tidak valid.")

    elif pilih == "3":
        print("Terima kasih telah menggunakan aplikasi ini.")
        break
    else:
        print("Pilihan tidak valid.")