# Dashboard Analisis Kualitas Udara - Wanliu Station

## 📊 Deskripsi Proyek
Dashboard interaktif untuk menganalisis kualitas udara di stasiun Wanliu, Beijing dari Maret 2013 hingga Februari 2017. Proyek ini menggunakan Air Quality Dataset untuk menjawab pertanyaan bisnis terkait pola polusi udara.

## 🎯 Pertanyaan Bisnis (SMART - Time-bound)
1. **Bagaimana pola konsentrasi PM2.5 berubah dari bulan ke bulan selama periode 2013-2017 di wilayah Wanliu?**
2. **Bagaimana hubungan antara konsentrasi PM2.5 dengan polutan lain (PM10, SO2, NO2, CO, O3) dapat membantu mengidentifikasi sumber polusi udara di wilayah Wanliu selama periode 2013-2017?**

## 📁 Struktur Folder
```
submission/
├── .streamlit/
│   └── config.toml            # Konfigurasi Streamlit
├── dashboard/
│   ├── main_data.csv          # Dataset untuk dashboard (35,064 rows)
│   └── dashboard.py           # File dashboard Streamlit
├── data/
│   └── data_1.csv             # Dataset mentah
├── notebook.ipynb             # Jupyter notebook analisis lengkap
├── README.md                  # Dokumentasi proyek
├── requirements.txt           # Dependencies Python
├── url.txt                    # URL Streamlit Cloud
└── .gitignore                 # Git ignore file
```

## 🚀 Cara Menjalankan Dashboard

### 1. Setup Environment
```bash
# Install dependencies
pip install -r requirements.txt
```

### 2. Jalankan Dashboard Lokal
```bash
# Masuk ke folder dashboard
cd dashboard

# Jalankan Streamlit
streamlit run dashboard.py
```

Dashboard akan terbuka di browser pada `http://localhost:8501`

## ✨ Fitur Dashboard
- ✅ **Pertanyaan Bisnis Time-bound**: Periode 2013-2017 tercantum jelas
- ✅ **Filter Tanggal Interaktif**: Filter data berdasarkan rentang tanggal
- ✅ **Visualisasi dengan Warna Informatif**: Merah (tertinggi), Biru (terendah), Abu-abu (lainnya)
- ✅ **Pola PM2.5 per Bulan**: Bar chart dengan highlight bulan tertinggi/terendah
- ✅ **Scatter Plots dengan Regression Line**: PM2.5 vs PM10 dan PM2.5 vs CO
- ✅ **Heatmap Korelasi**: Matriks korelasi antar polutan
- ✅ **Metrik Real-time**: Statistik yang berubah sesuai filter
- ✅ **Insight Detail**: Temuan spesifik dengan nilai tertinggi/terendah
- ✅ **Kesimpulan Lengkap**: Kesimpulan dan rekomendasi untuk stakeholder

## 📦 Dependencies
```txt
streamlit
pandas
numpy
matplotlib
seaborn
```

## 📈 Hasil Analisis
Dashboard menyajikan:
1. **Pola Musiman PM2.5 (2013-2017)**: Identifikasi bulan dengan polusi tertinggi dan terendah beserta alasannya
2. **Hubungan Antar Polutan**: Scatter plots dengan regression line untuk PM2.5 vs PM10 dan PM2.5 vs CO
3. **Korelasi Polutan**: Heatmap korelasi untuk identifikasi sumber polusi
4. **Kesimpulan & Rekomendasi**: Insight untuk pengambilan keputusan bisnis

## 🌐 Deploy ke Streamlit Cloud

### Langkah 1: Push ke GitHub
```bash
cd submission
git init
git add .
git commit -m "Dashboard Analisis Kualitas Udara - Final"
git remote add origin https://github.com/USERNAME/REPO-NAME.git
git branch -M main
git push -u origin main
```

### Langkah 2: Deploy di Streamlit Cloud
1. Buka https://share.streamlit.io/
2. Login dengan GitHub account
3. Klik **"New app"**
4. Isi form:
   - **Repository**: USERNAME/REPO-NAME
   - **Branch**: main
   - **Main file path**: `dashboard/dashboard.py`
5. Klik **"Deploy!"**
6. Tunggu 2-5 menit

### Langkah 3: Update url.txt
1. Copy URL dari Streamlit Cloud (format: `https://xxx.streamlit.app`)
2. Paste ke file `url.txt`
3. Commit dan push:
```bash
git add url.txt
git commit -m "Update URL Streamlit Cloud"
git push origin main
```

### ✅ Format URL yang Benar
- ✅ `https://username-repo-dashboard.streamlit.app`
- ❌ `http://localhost:8501`
- ❌ `https://github.com/username/repo`

## 📊 Dataset
**Air Quality Dataset** - PRSA Data Wanliu Station (2013-2017)
- Sumber: UCI Machine Learning Repository
- Periode: Maret 2013 - Februari 2017
- Total Records: 35,064 data points
- Variabel: PM2.5, PM10, SO2, NO2, CO, O3, Temperature, Pressure, dll.

## 👤 Author
Proyek Analisis Data - Dicoding Academy

## 📝 Catatan
Dashboard ini dibuat untuk memenuhi kriteria submission Dicoding dengan fokus pada:
- Pertanyaan bisnis SMART dengan Time-bound (2013-2017)
- Visualisasi data dengan warna informatif (merah, biru, abu-abu)
- Scatter plots dengan regression line untuk analisis bivariate
- Fitur interaktif (filter tanggal)
- Kesimpulan dan rekomendasi yang detail untuk stakeholder

## 🔧 Troubleshooting

**Error: ModuleNotFoundError**
- Pastikan `requirements.txt` ada di root folder

**Error: File not found**
- Pastikan `main_data.csv` ada di folder `dashboard/`

**Dashboard tidak muncul di Streamlit Cloud**
- Cek path file: `dashboard/dashboard.py`
- Cek log di Streamlit Cloud untuk error detail
