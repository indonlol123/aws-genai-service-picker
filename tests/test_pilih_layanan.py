import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pilih_layanan import rekomendasikan


def layanan_dari(kebutuhan):
    return [r[0] for r in rekomendasikan(kebutuhan)]


class TestRekomendasi(unittest.TestCase):
    def test_chatbot_ke_bedrock(self):
        self.assertIn("Amazon Bedrock",
                      layanan_dari("bikin chatbot untuk pelanggan"))

    def test_ringkas_dokumen_ke_bedrock(self):
        self.assertIn("Amazon Bedrock",
                      layanan_dari("ringkas dokumen PDF yang panjang"))

    def test_klasifikasi_gambar_ke_rekognition(self):
        self.assertIn("Amazon Rekognition",
                      layanan_dari("klasifikasi gambar produk"))

    def test_transkripsi_ke_transcribe(self):
        self.assertIn("Amazon Transcribe",
                      layanan_dari("transkripsi rekaman rapat"))

    def test_latih_model_sendiri_ke_sagemaker(self):
        self.assertIn("Amazon SageMaker",
                      layanan_dari("latih model sendiri dari dataset sendiri"))

    def test_kebutuhan_asing_kosong(self):
        self.assertEqual(rekomendasikan("masak nasi goreng"), [])

    def test_tidak_ada_layanan_dobel(self):
        hasil = layanan_dari("chatbot untuk meringkas dan menjawab pertanyaan")
        self.assertEqual(len(hasil), len(set(hasil)))


if __name__ == "__main__":
    unittest.main()
