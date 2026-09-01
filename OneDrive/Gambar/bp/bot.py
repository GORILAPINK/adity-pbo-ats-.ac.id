import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# 1. Data Array Psikolog (Opsi C)
DAFTAR_PSIKOLOG = [
    {
        "nama_psikolog": "Riky Zakaria, M.Psi",
        "bidang": "Psikologi Muda",
        "nomor_wa": "6281234567890"
    },
    {
        "nama_psikolog": "Budi Santoso, S.Psi., M.Psi",
        "bidang": "Trauma & Hubungan Seksual/IMS",
        "nomor_wa": "6289876543210"
    }
]

# 2. Data Array Bantuan Hukum (Opsi F)
DAFTAR_BANTUAN_HUKUM = [
    {
        "lembaga": "LBH Bandung / Paralegal Komunitas",
        "layanan": "Pendampingan Hukum & Kasus Kekerasan",
        "nomor_wa": "6281211112222"
    },
    {
        "lembaga": "Layanan Pengaduan SAPA 129",
        "layanan": "Perlindungan Perempuan & Anak",
        "nomor_wa": "628111129129"
    }
]

# 3. Data Array Yayasan Tes HIV Gratis (Opsi G)
DAFTAR_YAYASAN_TES_HIV = [
    {
        "nama_yayasan": "Yayasan Srikandi Perintis Mandiri",
        "pimpinan": "Berby Gita",
        "jangkauan": "Kota Cimahi, KBB (Puskesmas Pataruman & Batujajar)",
        "fokus": "Mobile VCT, Penanggulangan HIV/AIDS, Pendampingan Komunitas Marginal/Transgender",
        "alamat": "Jl. Ria No. 12, RT 02/RW 04, Kel. Cimahi, Kec. Cimahi Tengah, Kota Cimahi",
        "nomor_wa": "6281234567890"
    },
    {
        "nama_yayasan": "Yayasan Grapiks",
        "pimpinan": "Tim Yayasan Grapiks",
        "jangkauan": "Kabupaten Bandung (Cileunyi) & Sekitarnya",
        "fokus": "Pendampingan Kesehatan & Tes VCT",
        "alamat": "Cileunyi, Kabupaten Bandung, Jawa Barat",
        "nomor_wa": "628976405992"
    },
    {
        "nama_yayasan": "Yayasan Inti Muda Jawa Barat",
        "pimpinan": "Tim Inti Muda",
        "jangkauan": "Kota Bandung, KBB, Cimahi, & Sumedang",
        "fokus": "Konseling Sebaya & Pendampingan ODHIV Muda",
        "alamat": "Jawa Barat",
        "nomor_wa": "6281322223333"
    }
]

# Tautan Pendaftaran Listening Buddy
LINK_PENDAFTARAN = "https://bit.ly/pendaftaranlisteningbuddy"

@app.route('/', methods=['GET'])
def index():
    return jsonify({"status": "Online", "message": "API Ruang Curhat berjalan dengan baik."})

@app.route('/tanya', methods=['POST'])
def tanya():
    data = request.json or {}
    user_input = data.get('pesan', '').strip().upper()

    kata_kunci_salam = ['HALO', 'HI', 'HELLO', 'P', 'PING', 'MENU', 'BANTUAN', 'HELP', 'START']
    
    # 1. MENU UTAMA / SALAM
    if user_input in kata_kunci_salam or user_input not in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
        balasan_menu = (
            "👋 *Selamat Datang di Ruang Curhat*\n\n"
            "Silakan ketik huruf opsi di bawah ini untuk memilih layanan:\n\n"
            "🅰️ *Penjelasan Listening Buddy*\n"
            "🅱️ *Penjelasan Penyakit Kelamin & Pengobatannya*\n"
            "🅒 *Kontak Chat WhatsApp Psikolog*\n"
            "🅳 *Informasi Obat Wajib & Langkah Mendapatkannya*\n"
            "🅔 *Pendaftaran Listening Buddy*\n"
            "🅵 *Bantuan Hukum Kekerasan*\n"
            "🅖 *Layanan Tes / Cek HIV Gratis*\n\n"
            "📌 *Ketik A, B, C, D, E, F, atau G untuk melanjutkan.*"
        )
        return jsonify({"jawaban": balasan_menu})

    # 2. OPSI A: LISTENING BUDDY
    if user_input == 'A':
        balasan = (
            "🎧 *Penjelasan Listening Buddy*\n\n"
            "Listening Buddy oleh Inti Muda Jawa Barat adalah ruang aman dan layanan dukungan psikologis bagi "
            "populasi kunci serta Orang dengan HIV (ODHIV) muda usia 18–35 tahun.\n\n"
            "Program ini memfasilitasi konseling sebaya dan pertolongan pertama psikologis (Psychological First Aid) "
            "untuk menjaga kesehatan mental. Layanan ini menyediakan ruang aman bagi kamu untuk berbagi cerita "
            "secara 4 mata melalui daring (online) bersama teman dengar yang telah terlatih.\n\n"
            "📌 *Syarat & Ketentuan Layanan:*\n"
            "• Layanan ini bersifat sukarela dan gratis. Kamu berhak mengakhiri sesi kapan pun jika merasa tidak nyaman.\n"
            "• Identitas dan ceritamu akan dijaga kerahasiaannya. Informasimu tidak akan disebarkan tanpa izin, kecuali dalam keadaan darurat.\n"
            "• Listening Buddies yang mendampingimu adalah mahasiswa psikologi yang telah dilatih, menandatangani NDA (Perjanjian Kerahasiaan), "
            "dan berada di bawah pengawasan institusi pendidikan serta organisasi Inti Muda Jawa Barat."
        )
        return jsonify({"jawaban": balasan})

    # 3. OPSI B: PENYAKIT KELAMIN & PENGOBATAN
    if user_input == 'B':
        balasan = (
            "🦠 *Penjelasan Penyakit Kelamin (IMS) & Pengobatannya*\n\n"
            "Infeksi Menular Seksual (IMS) adalah infeksi yang ditularkan melalui hubungan seksual.\n\n"
            "📌 *Beberapa Jenis IMS Umum:*\n"
            "• **Sifilis (Raja Singa):** Infeksi bakteri Treponema pallidum.\n"
            "• **Gonore (Kencing Nanah):** Infeksi bakteri pemicu nyeri & cairan nanah.\n"
            "• **Klamidia:** Infeksi bakteri pemicu peradangan.\n"
            "• **Herpes Genital:** Infeksi virus HSV bintil air berulang.\n\n"
            "💊 *Metode Pengobatan:*\n"
            "• **Antibiotik:** Untuk infeksi bakteri.\n"
            "• **Antivirus:** Untuk menekan gejala virus.\n\n"
            "⚠️ *Sangat disarankan untuk tidak mengonsumsi obat keras tanpa resep medis resmi dari dokter.*"
        )
        return jsonify({"jawaban": balasan})

    # 4. OPSI C: KONTAK PSIKOLOG
    if user_input == 'C':
        balasan = "👩‍⚕️ *Berikut Kontak Chat WhatsApp Psikolog Kami:*\n\n"
        for r in DAFTAR_PSIKOLOG:
            link = f"https://wa.me/{r['nomor_wa']}"
            balasan += f"• *{r['nama_psikolog']}* ({r['bidang']})\n🔗 Chat via WA: {link}\n\n"
        return jsonify({"jawaban": balasan})

    # 5. OPSI D: OBAT WAJIB & LANGKAH MENDAPATKANNYA
    if user_input == 'D':
        balasan = (
            "💊 *Obat Wajib & Langkah Mendapatkannya*\n\n"
            "1️⃣ *Jenis Obat Terapi/Kesehatan:*\n"
            "   • **ARV (Antiretroviral):** Obat wajib penderita HIV.\n"
            "   • **Antibiotik Spesifik:** Obat wajib infeksi IMS.\n\n"
            "📋 *Langkah Mendapatkannya:*\n"
            "1. **Pemeriksaan Medis:** Kunjungi Puskesmas/Klinik VCT.\n"
            "2. **Tes Skrining:** Tes darah atau sampel cairan.\n"
            "3. **Konseling & Resep:** Menerima resep obat dari dokter.\n"
            "4. **Pengambilan Obat:** Di fasilitas pelayanan kesehatan resmi."
        )
        return jsonify({"jawaban": balasan})

    # 6. OPSI E: PENDAFTARAN LISTENING BUDDY
    if user_input == 'E':
        balasan = (
            "📝 *Pendaftaran Listening Buddy*\n\n"
            "Silakan isi formulir pendaftaran melalui tautan resmi di bawah ini:\n\n"
            f"🔗 **Link Pendaftaran:** {LINK_PENDAFTARAN}\n\n"
            "Tim kami akan menghubungi Anda setelah data pendaftaran terverifikasi."
        )
        return jsonify({"jawaban": balasan})

    # 7. OPSI F: BANTUAN HUKUM
    if user_input == 'F':
        balasan = "⚖️ *Berikut Kontak Lembaga Bantuan Hukum & Pendampingan Kasus Kekerasan:*\n\n"
        for h in DAFTAR_BANTUAN_HUKUM:
            link = f"https://wa.me/{h['nomor_wa']}"
            balasan += f"• *{h['lembaga']}*\n  Layanan: {h['layanan']}\n🔗 Chat via WA: {link}\n\n"
        return jsonify({"jawaban": balasan})

    # 8. OPSI G: DAFTAR YAYASAN TES HIV GRATIS
    if user_input == 'G':
        balasan = "🏥 *Daftar Yayasan & Layanan Tes HIV Gratis (VCT):*\n\n"
        for y in DAFTAR_YAYASAN_TES_HIV:
            link = f"https://wa.me/{y['nomor_wa']}"
            balasan += (
                f"• *{y['nama_yayasan']}*\n"
                f"  👤 *Pimpinan:* {y['pimpinan']}\n"
                f"  📍 *Jangkauan:* {y['jangkauan']}\n"
                f"  🎯 *Fokus:* {y['fokus']}\n"
                f"  🏠 *Alamat:* {y['alamat']}\n"
                f"  🔗 *Hubungi via WA:* {link}\n\n"
            )
        balasan += "💡 *Catatan:* Tes VCT/Mobile VCT dilakukan secara rahasia, ramah, dan gratis."
        return jsonify({"jawaban": balasan})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)