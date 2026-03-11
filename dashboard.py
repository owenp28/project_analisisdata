import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.set_page_config(page_title="Dashboard Kualitas Udara", layout="wide")

@st.cache_data
def load_data():
    try:
        if os.path.exists('main_data.csv'):
            file_path = 'main_data.csv'
        else:
            file_path = os.path.join(os.path.dirname(__file__), 'main_data.csv')
        
        df = pd.read_csv(file_path)
        df['Date'] = pd.to_datetime(df[['year', 'month', 'day', 'hour']])
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

data = load_data()

if data is None:
    st.error("Error: File main_data.csv tidak ditemukan!")
    st.stop()

st.title("🌍 Dashboard Analisis Kualitas Udara - Wanliu Station")
st.markdown("**Periode Data:** Maret 2013 - Februari 2017")

st.info("""📌 **Pertanyaan Bisnis:**
1. Bagaimana pola konsentrasi PM2.5 berubah dari bulan ke bulan selama periode 2013-2017 di wilayah Wanliu?
2. Bagaimana hubungan antara konsentrasi PM2.5 dengan polutan lain (PM10, SO2, NO2, CO, O3) dapat membantu mengidentifikasi sumber polusi udara di wilayah Wanliu selama periode 2013-2017?
""")

st.sidebar.header("⚙️ Filter Data")
min_date = data['Date'].min().date()
max_date = data['Date'].max().date()

start_date = pd.to_datetime(st.sidebar.date_input("Tanggal Mulai", value=min_date, min_value=min_date, max_value=max_date))
end_date = pd.to_datetime(st.sidebar.date_input("Tanggal Akhir", value=max_date, min_value=min_date, max_value=max_date))

filtered_data = data[(data['Date'] >= start_date) & (data['Date'] <= end_date)].copy()

st.sidebar.metric("Total Data Points", f"{len(filtered_data):,}")
st.info(f"📊 Menampilkan data dari **{start_date.date()}** hingga **{end_date.date()}**")

st.header("📈 Pertanyaan 1: Pola Konsentrasi PM2.5 per Bulan (2013-2017)")

filtered_data['Month'] = filtered_data['Date'].dt.month
monthly_pm25 = filtered_data.groupby('Month')['PM2.5'].mean()

col1, col2 = st.columns([2, 1])

with col1:
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = ['#d3d3d3'] * 12
    max_idx = monthly_pm25.idxmax() - 1
    min_idx = monthly_pm25.idxmin() - 1
    colors[max_idx] = '#e74c3c'
    colors[min_idx] = '#3498db'
    
    monthly_pm25.plot(kind='bar', ax=ax, color=colors, edgecolor='black')
    ax.set_xlabel('Bulan', fontsize=12, fontweight='bold')
    ax.set_ylabel('Rata-rata Konsentrasi PM2.5 (ug/m3)', fontsize=12, fontweight='bold')
    ax.set_title('Rata-rata Konsentrasi PM2.5 per Bulan', fontsize=14, fontweight='bold')
    ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des'], rotation=45)
    ax.grid(axis='y', alpha=0.3)
    
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#e74c3c', label='Tertinggi'),
        Patch(facecolor='#3498db', label='Terendah'),
        Patch(facecolor='#d3d3d3', label='Lainnya')
    ]
    ax.legend(handles=legend_elements, loc='upper right')
    
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("📊 Statistik")
    max_month = monthly_pm25.idxmax()
    max_value = monthly_pm25.max()
    min_month = monthly_pm25.idxmin()
    min_value = monthly_pm25.min()
    
    st.metric("Bulan Tertinggi", f"Bulan {max_month}", f"{max_value:.2f} ug/m3")
    st.metric("Bulan Terendah", f"Bulan {min_month}", f"{min_value:.2f} ug/m3")
    st.metric("Selisih", f"{max_value - min_value:.2f} ug/m3")

st.markdown("### 💡 Insight:")
st.markdown(f"""
- **Konsentrasi PM2.5 tertinggi** terjadi pada **Bulan {max_month}** dengan nilai **{max_value:.2f} ug/m3**. 
  Hal ini kemungkinan disebabkan oleh musim dingin di Beijing dimana penggunaan pemanas meningkat dan kondisi meteorologi kurang mendukung dispersi polutan.
- **Konsentrasi PM2.5 terendah** terjadi pada **Bulan {min_month}** dengan nilai **{min_value:.2f} ug/m3**.
  Periode ini biasanya memiliki curah hujan lebih tinggi yang membantu membersihkan polutan di udara.
- Terdapat **pola musiman yang jelas** dengan perbedaan **{max_value - min_value:.2f} ug/m3** antara bulan tertinggi dan terendah.
""")

st.divider()

st.header("🔗 Pertanyaan 2: Hubungan PM2.5 dengan Polutan Lain (2013-2017)")

st.subheader("Analisis Scatter Plot dengan Regression Line")

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(8, 6))
    scatter_data = filtered_data[['PM2.5', 'PM10']].dropna()
    ax.scatter(scatter_data['PM10'], scatter_data['PM2.5'], alpha=0.3, s=10, color='steelblue')
    
    z = np.polyfit(scatter_data['PM10'], scatter_data['PM2.5'], 1)
    p = np.poly1d(z)
    ax.plot(scatter_data['PM10'], p(scatter_data['PM10']), "r-", linewidth=2, label=f'y={z[0]:.2f}x+{z[1]:.2f}')
    
    ax.set_xlabel('PM10 (ug/m3)', fontweight='bold')
    ax.set_ylabel('PM2.5 (ug/m3)', fontweight='bold')
    ax.set_title('Hubungan PM2.5 vs PM10', fontweight='bold')
    ax.legend()
    ax.grid(alpha=0.3)
    st.pyplot(fig)
    plt.close()
    
    corr_pm10 = scatter_data['PM2.5'].corr(scatter_data['PM10'])
    st.metric("Korelasi PM2.5 vs PM10", f"{corr_pm10:.3f}")

with col2:
    fig, ax = plt.subplots(figsize=(8, 6))
    scatter_data = filtered_data[['PM2.5', 'CO']].dropna()
    ax.scatter(scatter_data['CO'], scatter_data['PM2.5'], alpha=0.3, s=10, color='orange')
    
    z = np.polyfit(scatter_data['CO'], scatter_data['PM2.5'], 1)
    p = np.poly1d(z)
    ax.plot(scatter_data['CO'], p(scatter_data['CO']), "r-", linewidth=2, label=f'y={z[0]:.3f}x+{z[1]:.2f}')
    
    ax.set_xlabel('CO (ug/m3)', fontweight='bold')
    ax.set_ylabel('PM2.5 (ug/m3)', fontweight='bold')
    ax.set_title('Hubungan PM2.5 vs CO', fontweight='bold')
    ax.legend()
    ax.grid(alpha=0.3)
    st.pyplot(fig)
    plt.close()
    
    corr_co = scatter_data['PM2.5'].corr(scatter_data['CO'])
    st.metric("Korelasi PM2.5 vs CO", f"{corr_co:.3f}")

st.divider()

st.subheader("Matriks Korelasi Antar Polutan")

pollutants = ['PM2.5', 'PM10', 'SO2', 'NO2', 'CO', 'O3']
correlation_data = filtered_data[pollutants].dropna()
correlation_matrix = correlation_data.corr()

col1, col2 = st.columns([2, 1])

with col1:
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(correlation_matrix, annot=True, fmt='.3f', cmap="coolwarm", 
               center=0, square=True, linewidths=2, ax=ax,
               cbar_kws={"shrink": 0.8}, vmin=-1, vmax=1)
    ax.set_title('Matriks Korelasi antara PM2.5 dan Polutan Lain', fontsize=14, fontweight='bold')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("📊 Korelasi dengan PM2.5")
    pm25_corr = correlation_matrix['PM2.5'].drop('PM2.5').sort_values(ascending=False)
    
    for pollutant, corr_value in pm25_corr.items():
        emoji = "🔴" if corr_value > 0.7 else "🟡" if corr_value > 0.4 else "🟢"
        st.metric(f"{emoji} {pollutant}", f"{corr_value:.3f}")

st.markdown("### 💡 Insight:")
highest_corr = pm25_corr.index[0]
highest_val = pm25_corr.values[0]
lowest_corr = pm25_corr.index[-1]
lowest_val = pm25_corr.values[-1]

st.markdown(f"""
- **{highest_corr}** memiliki korelasi tertinggi dengan PM2.5 (**{highest_val:.3f}**), menunjukkan kedua polutan ini kemungkinan berasal dari sumber yang sama (pembakaran bahan bakar fosil).
- **{lowest_corr}** memiliki korelasi terendah dengan PM2.5 (**{lowest_val:.3f}**), menunjukkan sumber dan pola yang berbeda.
- Scatter plot menunjukkan hubungan linear positif antara PM2.5 dengan PM10 dan CO, mengkonfirmasi korelasi yang kuat.
- Korelasi positif yang kuat antara PM2.5, PM10, dan polutan lain mengindikasikan bahwa polusi udara di area ini bersifat kompleks dan melibatkan berbagai sumber emisi.
""")

st.divider()

st.header("📋 Kesimpulan dan Rekomendasi")

st.markdown("### 🎯 Kesimpulan Utama:")
st.markdown(f"""
1. **Pola Musiman yang Signifikan (2013-2017):**
   - Konsentrasi PM2.5 menunjukkan variasi musiman dengan nilai tertinggi pada bulan {max_month} ({max_value:.2f} ug/m3) dan terendah pada bulan {min_month} ({min_value:.2f} ug/m3).
   - Perbedaan konsentrasi mencapai {max_value - min_value:.2f} ug/m3, menunjukkan pengaruh faktor musiman yang kuat.

2. **Hubungan Antar Polutan untuk Identifikasi Sumber (2013-2017):**
   - PM2.5 berkorelasi sangat kuat dengan {highest_corr} (r={highest_val:.3f}), mengindikasikan sumber emisi yang sama.
   - Hubungan linear positif antara PM2.5 dengan PM10 dan CO menunjukkan bahwa polutan ini berasal dari aktivitas pembakaran yang sama.
   - Semua polutan utama (PM10, SO2, NO2, CO) menunjukkan korelasi positif, menandakan masalah polusi udara yang kompleks.

3. **Tingkat Polusi:**
   - Rata-rata PM2.5 tahunan: **{filtered_data['PM2.5'].mean():.2f} ug/m3** (jauh melebihi standar WHO: 5 ug/m3)
   - Periode kritis: Bulan-bulan musim dingin memerlukan perhatian khusus.
""")

st.markdown("### 💼 Rekomendasi untuk Stakeholder:")
st.markdown("""
1. **Kebijakan Jangka Pendek:**
   - Implementasikan sistem peringatan dini kualitas udara pada bulan-bulan dengan konsentrasi PM2.5 tinggi.
   - Batasi aktivitas outdoor dan operasional industri saat konsentrasi PM2.5 melebihi ambang batas berbahaya.
   - Sediakan masker N95 gratis untuk masyarakat selama periode polusi tinggi.

2. **Kebijakan Jangka Menengah:**
   - Tingkatkan pengawasan emisi industri, terutama pada musim dingin.
   - Promosikan penggunaan transportasi umum dan kendaraan listrik untuk mengurangi emisi NO2 dan CO.
   - Implementasikan program penghijauan kota untuk meningkatkan kualitas udara.

3. **Kebijakan Jangka Panjang:**
   - Transisi ke energi bersih dan terbarukan untuk mengurangi ketergantungan pada batu bara.
   - Perkuat regulasi emisi kendaraan dan industri dengan standar yang lebih ketat.
   - Investasi dalam teknologi monitoring kualitas udara real-time di seluruh kota.

4. **Monitoring dan Evaluasi:**
   - Lakukan monitoring kontinyu terhadap semua polutan, tidak hanya PM2.5.
   - Evaluasi efektivitas kebijakan setiap 6 bulan dengan membandingkan data historis.
   - Libatkan masyarakat dalam program citizen science untuk monitoring kualitas udara.
""")

st.success("✅ Dashboard ini dapat digunakan sebagai dasar pengambilan keputusan untuk meningkatkan kualitas udara di wilayah Wanliu, Beijing.")

st.divider()
st.caption("📊 Data Source: PRSA Data Wanliu Station (2013-2017) | Dashboard dibuat dengan Streamlit")
