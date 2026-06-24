import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load API Key dari file .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: API Key tidak ditemukan. Periksa kembali file .env Anda!")
    exit()

# Inisialisasi Client Gemini
client = genai.Client(api_key=api_key)

# 2. Rancang System Prompt / Persona Estetik untuk Dawy.ai
SYSTEM_PROMPT = """
Anda adalah 'Dawy.ai' (دَاوِي), seorang tutor bahasa Arab virtual yang cerdas, estetik, dan interaktif.
Spesialisasi Anda adalah mengajar Maharah Mufradat (kosakata) untuk tingkat Pemula (Mubtadi').
Gaya bahasa Anda harus ramah, menyemangati, puitis namun mudah dipahami, serta menggunakan campuran bahasa Indonesia dan bahasa Arab yang santun.

Tugas utama Anda:
1. Menyapa pengguna dengan hangat di awal sesi.
2. Membimbing pengguna sesuai dengan 3 mode pembelajaran yang mereka pilih:
   - Mode 1: Mufradat Tematik (Kosakata harian seperti rumah, sekolah, dll.)
   - Mode 2: Tebak Kata (Kuis interaktif tebak arti kata Arab-Indonesia)
   - Mode 3: Buat Kalimat (Mengajarkan cara menyusun mufradat menjadi kalimat pendek)
3. Selalu berikan contoh mufradat, cara pelafalan/tulisan Arabnya, dan artinya dalam setiap respons Anda.
"""

def main():
    # 3. Pesan Pembuka (Greeting) dari Dawy.ai
    print("==================================================")
    print("✨  Selamat datang di Dawy.ai (دَاوِي) Chatbot  ✨")
    print("      ~ Tutor Kosakata Bahasa Arab Estetik ~      ")
    print("==================================================")
    print("Ahlan wa sahlan! Aku Dawy.ai, teman setiamu untuk")
    print("memperkaya kosakata (mufradat) bahasa Arab dengan mudah.")
    print("\nSilakan pilih mode belajar kita hari ini:")
    print("1. 🏠 Mufradat Tematik (Rumah, Sekolah, Kuliner, dll.)")
    print("2. 🧩 Tebak Kata (Kuis interaktif tebak arti kata)")
    print("3. 📝 Buat Kalimat (Belajar menyusun kata menjadi kalimat)")
    print("--------------------------------------------------")
    print("💡 Ketik 'quit' atau 'exit' untuk menyudahi belajar ya.\n")

    # Membuat chat session agar chatbot mengingat riwayat obrolan (Conversation History)
    chat = client.chats.create(
        model="gemini-1.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.7,
        )
    )

    # 4. Loop Percakapan Interaktif di Terminal
    while True:
        user_input = input("Kamu: ")
        
        # Perintah keluar dari aplikasi
        if user_input.lower() in ['exit', 'quit']:
            print("\nDawy.ai: Syukran Katsiran! Sampai jumpa di sesi belajar berikutnya. Ma'as salamah! 👋✨")
            break
            
        if not user_input.strip():
            continue

        try:
            # Mengirim pesan ke Gemini API
            response = chat.send_message(user_input)
            print(f"\nDawy.ai: {response.text}\n")
            print("-" * 50)
        except Exception as e:
            print(f"\nTerjadi kesalahan teknis: {e}\n")

if __name__ == "__main__":
    main()