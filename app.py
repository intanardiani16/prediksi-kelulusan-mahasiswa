import streamlit as st
import pandas as pd
import pickle
import os

# Konfigurasi Halaman
st.set_page_config(
    page_title="Prediksi Kelulusan Mahasiswa",
    page_icon="🎓",
    layout="centered"
)

# Judul Aplikasi
st.title("🎓 Prediksi Kelulusan Mahasiswa")
st.markdown("Aplikasi Dashboard (Rapid Prototyping) untuk memprediksi ketepatan waktu kelulusan mahasiswa.")
st.divider()

# Fungsi untuk memuat model (di-cache agar tidak memuat ulang setiap interaksi)
@st.cache_resource
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'model.pkl')
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    return model

try:
    model = load_model()
except FileNotFoundError:
    st.error("Model tidak ditemukan. Pastikan file `models/model.pkl` tersedia.")
    st.stop()
except Exception as e:
    st.error(f"Terjadi kesalahan saat memuat model: {e}")
    st.stop()

# Spesifikasi UI/UX: Layout Dua Kolom
col1, col2 = st.columns(2)

with col1:
    st.subheader("Data Diri")
    jenis_kelamin = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
    status_mahasiswa = st.selectbox("Status Mahasiswa", ["Tidak Bekerja", "Bekerja"])
    status_nikah = st.selectbox("Status Nikah", ["Belum Menikah", "Menikah"])
    umur = st.slider("Umur", min_value=17, max_value=40, value=20)

with col2:
    st.subheader("Nilai Akademik")
    ips_1 = st.slider("IPS Semester 1", min_value=0.0, max_value=4.0, value=3.0, step=0.01)
    ips_2 = st.slider("IPS Semester 2", min_value=0.0, max_value=4.0, value=3.0, step=0.01)
    ips_3 = st.slider("IPS Semester 3", min_value=0.0, max_value=4.0, value=3.0, step=0.01)
    ips_4 = st.slider("IPS Semester 4", min_value=0.0, max_value=4.0, value=3.0, step=0.01)

st.divider()

# Tombol Eksekusi
if st.button("Prediksi Sekarang!", use_container_width=True, type="primary"):
    
    # 1. Transformasi Data (Preprocessing)
    jk_val = 1 if jenis_kelamin == "Laki-laki" else 0
    sm_val = 1 if status_mahasiswa == "Bekerja" else 0
    sn_val = 1 if status_nikah == "Menikah" else 0
    
    # 2. Konstruksi DataFrame
    # Nama kolom berhuruf kapital sesuai dengan format training model
    input_data = pd.DataFrame([{
        'JENIS_KELAMIN': jk_val,
        'STATUS_MAHASISWA': sm_val,
        'UMUR': umur,
        'STATUS_NIKAH': sn_val,
        'IPS_1': ips_1,
        'IPS_2': ips_2,
        'IPS_3': ips_3,
        'IPS_4': ips_4
    }])
    
    # 3. Prediksi Model
    try:
        prediction = model.predict(input_data)[0]
        
        # 4. Output UI
        if prediction == 1:
            st.success("🎉 LULUS TEPAT WAKTU")
            st.balloons()
        else:
            st.error("⚠️ LULUS TERLAMBAT")
    except Exception as e:
        st.error(f"Terjadi kesalahan saat melakukan prediksi: {e}")
