import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Data Array Psikolog
DAFTAR_PSIKOLOG = [
    {"nama_psikolog": "Riky Zakaria, M.Psi", "bidang": "Psikologi Muda", "nomor_wa": "6281234567890"},
    {"nama_psikolog": "Budi Santoso, S.Psi., M.Psi", "bidang": "Trauma & Hubungan Seksual/IMS", "nomor_wa": "6289876543210"}
]

# Data Array Bantuan Hukum
DAFTAR_BANTUAN_HUKUM = [
    {"lembaga": "LBH Bandung / Paralegal Komunitas", "layanan": "Pendampingan Hukum & Kasus Kekerasan", "nomor_wa": "6281211112222"},
    {"lembaga": "Layanan Pengaduan SAPA 129", "layanan": "Perlindungan Perempuan & Anak", "nomor_wa": "628111129129"}
]

# Data Array Yayasan Tes HIV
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

LINK_PENDAFTARAN = "https://bit.ly/pendaftaranlisteningbuddy"

@app.route('/', methods=['GET'])
def index():
    return jsonify({"status": "Online", "message": "API Ruang Curhat Active"}), 200

@app.route('/tanya', methods=['POST'])
def tanya():
    try:
        # Pembacaan payload JSON secara aman
        data = request.get_json(force=True, silent=True) or {}
        user_input = str(data.get('pesan', '')).strip().upper()

        kata_kunci_salam = ['HALO', 'HI', 'HELLO', 'P', 'PING', 'MENU', 'BANTUAN', 'HELP', 'START']
        
        # Opsi Menu Utama
        if not user_input or user_input in kata_kunci_salam or user_input not in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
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
            return jsonify({"jawaban": balasan_menu}), 200

        if user_input == 'A':
            balasan = (
                "🎧 *Penjelasan Listening Buddy*\n\n"
                "Listening Buddy oleh Inti Muda Jawa Barat adalah ruang aman dan layanan dukungan psikologis bagi "
                "populasi kunci serta Orang dengan HIV (ODHIV) muda usia 18–35 tahun.\n\n"
                "Program ini memfasilitasi konseling sebaya dan pertolongan pertama psikologis (Psychological First Aid) "
                "untuk menjaga kesehatan mental."
            )
            return jsonify({"jawaban": balasan}), 200

        if user_input == 'B':
            balasan = (
                "🦠 *Penjelasan Penyakit Kelamin (IMS) & Pengobatannya*\n\n"
                "Infeksi Menular Seksual (IMS) adalah infeksi yang ditularkan melalui hubungan seksual.\n\n"
                "• **Sifilis (Raja Singa):** Infeksi bakteri Treponema pallidum.\n"
                "• **Gonore (Kencing Nanah):** Infeksi bakteri pemicu nyeri & cairan nanah.\n\n"
                "⚠️ *Sangat disarankan untuk tidak mengonsumsi obat keras tanpa resep medis resmi dari dokter.*"
            )
            return jsonify({"jawaban": balasan}), 200

        if user_input == 'C':
            balasan = "👩‍⚕️ *Berikut Kontak Chat WhatsApp Psikolog Kami:*\n\n"
            for r in DAFTAR_PSIKOLOG:
                balasan += f"• *{r['nama_psikolog']}* ({r['bidang']})\n🔗 https://wa.me/{r['nomor_wa']}\n\n"
            return jsonify({"jawaban": balasan}), 200

        if user_input == 'D':
            balasan = (
                "💊 *Obat Wajib & Langkah Mendapatkannya*\n\n"
                "1. **ARV (Antiretroviral):** Obat wajib penderita HIV.\n"
                "2. **Pemeriksaan Medis:** Kunjungi Puskesmas/Klinik VCT terdekat."
            )
            return jsonify({"jawaban": balasan}), 200

        if user_input == 'E':
            balasan = f"📝 *Pendaftaran Listening Buddy*\n\nIsi formulir pada tautan resmi berikut:\n🔗 {LINK_PENDAFTARAN}"
            return jsonify({"jawaban": balasan}), 200

        if user_input == 'F':
            balasan = "⚖️ *Berikut Kontak Lembaga Bantuan Hukum:*\n\n"
            for h in DAFTAR_BANTUAN_HUKUM:
                balasan += f"• *{h['lembaga']}*\n  Layanan: {h['layanan']}\n🔗 https://wa.me/{h['nomor_wa']}\n\n"
            return jsonify({"jawaban": balasan}), 200

        if user_input == 'G':
            balasan = "🏥 *Daftar Yayasan & Layanan Tes HIV Gratis (VCT):*\n\n"
            for y in DAFTAR_YAYASAN_TES_HIV:
                balasan += f"• *{y['nama_yayasan']}*\n  📍 {y['jangkauan']}\n🔗 https://wa.me/{y['nomor_wa']}\n\n"
            return jsonify({"jawaban": balasan}), 200

    except Exception as e:
        return jsonify({"jawaban": f"Terjadi kesalahan pada server: {str(e)}"}), 200


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)