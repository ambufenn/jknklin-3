
# ai_model.py
import pandas as pd
import joblib

# ========== MODEL PLACEHOLDER ==========
# Semua kode di bawah ini DIKOMENTARI sampai model siap

# --- Fraud Detection Model ---
# class FraudDetectionModel:
#     def __init__(self, model_path):
#         self.model = joblib.load(model_path)
#     
#     @staticmethod
#     def load(path):
#         return FraudDetectionModel(path)
#     
#     def predict(self, row):
#         """
#         Prediksi skor kecurangan (0.0 - 1.0)
#         Butuh kolom: usia, diagnosis, klaim, lama_rawat, riwayat_klaim
#         """
#         # Lakukan feature engineering
#         features = self._extract_features(row)
#         return self.model.predict_proba([features])[0][1]  # probabilitas kelas "curang"
#     
#     def _extract_features(self, row):
#         # Implementasi feature engineering
#         return [
#             row.get("usia", 30),
#             len(row.get("Diagnosis", "")),
#             row.get("Klaim", 0),
#             row.get("hari", 1),
#             row.get("riwayat_klaim_12_bulan", 0)
#         ]

# --- Claim Classifier ---
# class ClaimClassifier:
#     def __init__(self, model_path):
#         self.model = joblib.load(model_path)
#     
#     @staticmethod
#     def load(path):
#         return ClaimClassifier(path)
#     
#     def predict(self, row):
#         """
#         Klasifikasi: "wajar", "mencurigakan", "berisiko_tinggi"
#         """
#         features = self._extract_features(row)
#         label = self.model.predict([features])[0]
#         mapping = {0: "wajar", 1: "mencurigakan", 2: "berisiko_tinggi"}
#         return mapping.get(label, "wajar")
#     
#     def _extract_features(self, row):
#         # Sama seperti di FraudDetectionModel
#         return [
#             row.get("usia", 30),
#             len(row.get("Diagnosis", "")),
#             row.get("Klaim", 0),
#             row.get("hari", 1),
#             row.get("riwayat_klaim_12_bulan", 0)
#         ]

# ========== CONTOH PENGGUNAAN DI BPJS_UTILS ==========
# Di file bpjs_utils.py, tambahkan:
# 
# from ai_model import FraudDetectionModel, ClaimClassifier
# 
# # Load model sekali
# FRAUD_MODEL = FraudDetectionModel.load("models/fraud_v1.pkl")
# CLAIM_MODEL = ClaimClassifier.load("models/claim_v1.pkl")
# 
# # Prediksi untuk setiap klaim
# riwayat_df["fraud_score"] = riwayat_df.apply(lambda row: FRAUD_MODEL.predict(row), axis=1)
# riwayat_df["klasifikasi"] = riwayat_df.apply(lambda row: CLAIM_MODEL.predict(row), axis=1)
# 
# # Gunakan hasil prediksi di UI:
# if row["fraud_score"] > 0.7:
#     st.warning("🚨 Klaim berisiko tinggi!")
#     st.write(f"Skor kecurangan: {row['fraud_score']:.2f}")

