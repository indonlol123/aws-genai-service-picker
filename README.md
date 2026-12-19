# AWS GenAI Service Picker

Setelah kelas Cloud dan Gen AI on AWS di Dicoding selesai, skor 100 tanggal
17 Desember 2026, aku mau memastikan materinya nempel. Bagian yang menurutku
paling sering membingungkan itu memilih layanan: kebutuhan yang mirip bisa
dikerjakan beberapa layanan AWS, dan salah pilih ujungnya ribet sendiri.

Skrip kecil ini menerima kebutuhan dalam bahasa sehari hari, lalu
merekomendasikan layanan AWS yang cocok beserta alasannya. Contoh:

```bash
python pilih_layanan.py "saya mau bikin chatbot untuk menjawab pertanyaan pelanggan"
python pilih_layanan.py "ringkas dokumen PDF yang panjang"
python pilih_layanan.py --interaktif
```

Layanan yang dikenali antara lain Amazon Bedrock untuk model generatif,
SageMaker untuk melatih model sendiri, Rekognition untuk gambar, Transcribe
untuk suara jadi teks, Polly untuk teks jadi suara, Comprehend untuk analisis
teks, Translate untuk terjemahan, dan Textract untuk membaca dokumen hasil
pindai.

Catatan biaya di skrip ini kualitatif saja, misalnya dibayar per permintaan
atau per jam instance jalan. Angka harga persisnya berubah ubah dan beda per
region, jadi selalu cek kalkulator harga AWS sebelum memutuskan.

Tesnya:

```bash
python -m unittest discover tests
```
