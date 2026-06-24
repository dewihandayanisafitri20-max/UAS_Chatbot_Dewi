# Dawy.ai (دَاوِي) - Chatbot Pembelajaran Mufradat Bahasa Arab

Dawy.ai adalah aplikasi chatbot pintar berbasis Kecerdasan Buatan (AI) yang dirancang khusus untuk membantu pelajar tingkat pemula dalam memahami, menghafal, dan mempraktikkan kosakata (Mufradat) bahasa Arab secara interaktif melalui antarmuka terminal.

## Identitas Pengembang
- Nama: Dewi Handayani Safitri
- NIM: 1232030113
- Prodi: Pendidikan Bahasa Arab (PBA) - Semester 6
- Mata Kuliah: AI

## Spesifikasi Chatbot
- Nama Persona: Dawy.ai (دَاوِي)
- Fokus Maharah: Mufradat (Kosakata)
- Target Pengguna: Pemula (Mubtadi')
- Layanan API: Google Gemini API (Model: gemini-2.5-flash)

## Fitur Utama Aplikasi
1. Persona Tutor Estetik: Dawy.ai berperan sebagai pengajar virtual yang ramah, santun, dan puitis dengan kombinasi bahasa Indonesia dan Arab.
2. Conversation History: Chatbot mampu mengingat riwayat obrolan dalam satu sesi percakapan sehingga komunikasi terasa mengalir dan kontekstual.
3. 3 Mode Pembelajaran:
   - *Mode 1: Mufradat Tematik* (Mempelajari kosakata harian berdasarkan tema tertentu).
   - *Mode 2: Tebak Kata* (Kuis interaktif tebak arti kata Arab-Indonesia).
   - *Mode 3: Buat Kalimat* (Latihan menyusun mufradat menjadi kalimat pendek yang benar).
4. Perintah Keluar: Pengguna dapat menutup aplikasi kapan saja dengan mengetik `exit` atau `quit`.

## Struktur Repositori
- `chatbot.py` : File utama aplikasi chatbot.
- `requirements.txt` : Daftar library Python yang digunakan.
- `.env.example` : Template konfigurasi variabel lingkungan.
- `.gitignore` : Berkas untuk menyembunyikan file rahasia (.env).
- `README.md` : Dokumentasi lengkap proyek.

## Cara Instalasi dan Menjalankan
1. Clone atau download repositori GitHub ini.
2. Duplikat file `.env.example` menjadi `.env`, lalu masukkan API Key Gemini Anda di dalamnya.
3. Buka terminal di folder proyek, lalu instal library dengan perintah:
```bash
   pip install -r requirements.txt