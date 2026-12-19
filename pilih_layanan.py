"""Rekomendasi layanan AWS dari kebutuhan berbahasa sehari hari.

Implementasi materi kelas Cloud dan Gen AI on AWS dari Dicoding.
"""

import argparse
import sys

# kata kunci, layanan, alasan, catatan biaya kualitatif
ATURAN = [
    (["chatbot", "chat bot", "asisten virtual", "menjawab pertanyaan"],
     "Amazon Bedrock",
     "akses model generatif siap pakai lewat API, tanpa mengelola server model sendiri",
     "dibayar per token yang diproses, tidak ada biaya saat tidak dipakai"),
    (["ringkas", "meringkas", "ringkasan", "summarize"],
     "Amazon Bedrock",
     "model generatif cocok untuk meringkas dokumen panjang dengan instruksi yang jelas",
     "dibayar per token, dokumen panjang berarti token lebih banyak"),
    (["klasifikasi gambar", "deteksi wajah", "kenali gambar", "moderasi gambar"],
     "Amazon Rekognition",
     "layanan visi siap pakai untuk label gambar, wajah, dan moderasi konten",
     "dibayar per gambar yang dianalisis"),
    (["suara jadi teks", "transkripsi", "transcribe", "rekaman rapat"],
     "Amazon Transcribe",
     "mengubah rekaman suara jadi teks, mendukung banyak bahasa",
     "dibayar per detik audio yang diproses"),
    (["teks jadi suara", "text to speech", "suara narasi", "dibacakan"],
     "Amazon Polly",
     "mengubah teks jadi suara yang terdengar natural untuk narasi dan aplikasi",
     "dibayar per karakter yang diubah jadi suara"),
    (["sentimen", "analisis teks", "ekstrak entitas", "kata kunci dari teks"],
     "Amazon Comprehend",
     "analisis teks siap pakai: sentimen, entitas, frasa kunci, dan bahasa",
     "dibayar per unit teks yang dianalisis"),
    (["terjemah", "translate", "alih bahasa"],
     "Amazon Translate",
     "terjemahan mesin antar bahasa yang bisa dipanggil lewat API",
     "dibayar per karakter yang diterjemahkan"),
    (["ocr", "pindai dokumen", "scan ktp", "baca formulir", "ekstrak tabel"],
     "Amazon Textract",
     "membaca teks, formulir, dan tabel dari dokumen hasil pindai",
     "dibayar per halaman yang diproses"),
    (["latih model sendiri", "training model", "dataset sendiri", "fine tuning", "fine-tuning"],
     "Amazon SageMaker",
     "untuk melatih, menyetel, dan men-deploy model machine learning sendiri",
     "dibayar per jam instance training dan endpoint yang jalan, matikan bila tidak dipakai"),
    (["cari dokumen", "pencarian semantik", "rag", "tanya jawab dari dokumen"],
     "Amazon Bedrock Knowledge Bases",
     "menghubungkan model generatif ke dokumen sendiri untuk tanya jawab berbasis sumber",
     "ada biaya penyimpanan vektor dan per token, cek dulu skala dokumennya"),
]


def rekomendasikan(kebutuhan):
    """Kembalikan daftar rekomendasi (layanan, alasan, biaya) yang cocok."""
    teks = kebutuhan.lower()
    hasil = []
    layanan_terlihat = set()
    for kata_kunci, layanan, alasan, biaya in ATURAN:
        if layanan in layanan_terlihat:
            continue
        if any(k in teks for k in kata_kunci):
            hasil.append((layanan, alasan, biaya))
            layanan_terlihat.add(layanan)
    return hasil


def tampilkan(kebutuhan):
    hasil = rekomendasikan(kebutuhan)
    if not hasil:
        print("Belum ketemu layanan yang cocok dari kata kuncinya.")
        print("Coba jelaskan kebutuhannya dengan kata lain, misalnya chatbot,")
        print("ringkas dokumen, klasifikasi gambar, atau transkripsi suara.")
        return 1
    print(f"Untuk kebutuhan: {kebutuhan}")
    for layanan, alasan, biaya in hasil:
        print(f"\n{layanan}")
        print(f"  alasan: {alasan}")
        print(f"  biaya : {biaya}")
    print("\nHarga persisnya cek di kalkulator harga AWS, beda region beda harga.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Rekomendasi layanan AWS dari kebutuhan sehari hari")
    parser.add_argument("kebutuhan", nargs="*", help="kebutuhanmu, bebas ditulis")
    parser.add_argument("--interaktif", action="store_true",
                        help="tanya jawab di terminal")
    args = parser.parse_args(argv)
    if args.interaktif:
        print("Tulis kebutuhanmu, kosongkan lalu Enter untuk berhenti.")
        while True:
            try:
                kebutuhan = input("> ").strip()
            except EOFError:
                break
            if not kebutuhan:
                break
            tampilkan(kebutuhan)
            print()
        return 0
    if not args.kebutuhan:
        parser.print_help()
        return 2
    return tampilkan(" ".join(args.kebutuhan))


if __name__ == "__main__":
    raise SystemExit(main())
