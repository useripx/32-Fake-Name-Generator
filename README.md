<div align="center">

# 🪪 Fake Name Generator (Global)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/github-repo-size/useripx/32-Fake-Name-Generator?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![PyInstaller](https://img.shields.io/badge/Build-PyInstaller-orange?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Aplikasi GUI untuk membuat (generate) kombinasi nama acak lengkap berdasarkan basis data nama lokal dari berbagai negara di seluruh dunia.**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 32 (Fake Name Generator / FFF)** adalah sebuah aplikasi desktop interaktif yang dibuat dengan pustaka *Tkinter*. Aplikasi ini dirancang untuk mensimulasikan dan menghasilkan kombinasi nama lengkap palsu (Fake Name) berdasarkan karakteristik nama depan (*first name*), nama tengah (*middle name*), dan nama belakang (*last name*) dari **ratusan negara** yang berbeda (mulai dari Indonesia, Amerika, Jepang, Prancis, Zimbabwe, hingga negara-negara kecil seperti Vanuatu dan Vatican).

Alat ini sangat bermanfaat bagi para pengembang aplikasi (developer) atau penguji perangkat lunak (QA tester) yang membutuhkan data "dummy" berupa nama-nama pengguna (user) realistis dari demografi negara tertentu untuk mengisi basis data saat proses *testing*.

## ✨ Fitur Utama

- 🌍 **Basis Data Global** — Memuat direktori (dictionary) yang masif berisi elemen nama acak khas lokal dari lebih dari 100 negara.
- 🔀 **Sistem Pengacakan Akurat** — Memanfaatkan modul `random` bawaan untuk memilih secara dinamis urutan nama yang unik pada setiap klik.
- ⚙️ **Opsi Nama Tengah** — Fitur interaktif *Checkbutton* yang memungkinkan pengguna memilih format "Nama Depan + Nama Belakang" (misal: Budi Wijaya) atau "Nama Depan + Tengah + Belakang" (misal: Budi Surya Wijaya).
- 🖼️ **Antarmuka Minimalis** — Antarmuka grafis yang ramah pengguna menggunakan `ttk.Combobox` (dropdown negara) dan `ttk.Entry` (kotak hasil yang bisa disalin).
- 📦 **Standalone Executable** — Dilengkapi konfigurasi `FFF.spec` untuk mem-build aplikasi menjadi `.exe` mandiri via PyInstaller.

## 📁 Struktur Proyek

```
32/
├── FFF.py          # Source code utama (GUI dan Dataset Nama)
├── FFF.spec        # Konfigurasi build PyInstaller 
├── img.ico         # Icon jendela program
├── build/          # Direktori build sementara
└── dist/           # Direktori hasil distribusi / kompilasi executables
```

## 🚀 Cara Menjalankan

### Prasyarat

- Python 3.x terinstal di komputer.
- Tidak memerlukan modul eksternal pihak ketiga (sepenuhnya mengandalkan Standard Library: `tkinter` dan `random`).

### Menjalankan Program (Kode Sumber)

Arahkan terminal ke dalam folder ini, kemudian jalankan:

```bash
python FFF.py
```

### Panduan Penggunaan Aplikasi

1. Jendela aplikasi berjudul **"Nama Generator Berdasarkan Negara"** akan muncul.
2. Pada bagian `Pilih Negara:`, buka menu *dropdown* (Combobox) dan pilih negara yang diinginkan (misal: *Indonesia*).
3. (Opsional) Centang kotak **"Sertakan Nama Tengah"** jika Anda ingin format nama 3 kata.
4. Klik tombol **"Generate"**.
5. Nama palsu yang dihasilkan akan tampil di kotak teks bawah, dan dapat Anda *Copy/Paste* dengan menyorotnya.

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| GUI Framework | `tkinter` & `tkinter.ttk` (Native) |
| Logika Acak | Modul `random` |
| Struktur Data | Nested Dictionary Python (`names_data`) |
| Build Tool | PyInstaller (Stand-alone exe maker) |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
