const { default: makeWASocket, useMultiFileAuthState, DisconnectReason } = require('@whiskeysockets/baileys');
const qrcode = require('qrcode-terminal');
const axios = require('axios');

// Tautan API Flask publik dari Railway (Tambahkan https://)
const API_URL = "https://proto-production-aacb.up.railway.app/tanya";

async function startBot() {
    const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys');
    
    const sock = makeWASocket({
        auth: state
    });

    sock.ev.on('creds.update', saveCreds);

    sock.ev.on('connection.update', (update) => {
        const { connection, lastDisconnect, qr } = update;
        
        if (qr) {
            console.log('\nScan QR Code berikut menggunakan WhatsApp di HP kamu:\n');
            qrcode.generate(qr, { small: true });
        }

        if (connection === 'close') {
            const shouldReconnect = lastDisconnect?.error?.output?.statusCode !== DisconnectReason.loggedOut;
            if (shouldReconnect) startBot();
        } else if (connection === 'open') {
            console.log('✅ Bot WhatsApp Berhasil Terhubung!');
        }
    });

    sock.ev.on('messages.upsert', async (m) => {
        const msg = m.messages[0];
        if (!msg.message || msg.key.fromMe) return;

        const senderNumber = msg.key.remoteJid;
        const textMessage = msg.message.conversation || msg.message.extendedTextMessage?.text;

        if (textMessage) {
            try {
                // Mengirim request ke server Railway
                const response = await axios.post(API_URL, {
                    nomor: senderNumber,
                    pesan: textMessage
                });

                const jawaban = response.data.jawaban;
                await sock.sendMessage(senderNumber, { text: jawaban });
            } catch (error) {
                console.error('Gagal terhubung ke Flask Railway:', error.message);
            }
        }
    });
}

startBot();