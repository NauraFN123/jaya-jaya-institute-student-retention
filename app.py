import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Set page title
st.set_page_config(page_title="Jaya Jaya Institut - Student Monitoring", layout="wide")

# Load Model dan Saved Columns
@st.cache_resource
def load_model():
    model = joblib.load('model_dropout.pkl')
    saved_columns = joblib.load('feature_columns.pkl')
    return model, saved_columns

model, saved_columns = load_model()

# Header
st.title("🎓 Student Dropout Analytics & Prediction")
st.markdown("Dashboard ini dirancang untuk mendeteksi risiko dropout mahasiswa Jaya Jaya Institut secara dini.")

# --- SIDEBAR: PREDIKSI OTOMATIS ---
st.sidebar.header("Input Data Mahasiswa Baru")
def user_input_features():
    sem1_enrolled = st.sidebar.number_input("Unit Enrolled Sem 1", 0, 30, 6)
    sem1_approved = st.sidebar.number_input("Unit Approved Sem 1", 0, 30, 6)
    sem1_grade = st.sidebar.slider("Grade Sem 1", 0.0, 20.0, 12.0)
    
    sem2_enrolled = st.sidebar.number_input("Unit Enrolled Sem 2", 0, 30, 6)
    sem2_approved = st.sidebar.number_input("Unit Approved Sem 2", 0, 30, 6)
    sem2_grade = st.sidebar.slider("Grade Sem 2", 0.0, 20.0, 12.0)
    
    age = st.sidebar.slider("Age at Enrollment", 17, 60, 20)
    scholarship = st.sidebar.selectbox("Scholarship Holder? (0: No, 1: Yes)", [0, 1])
    debtor = st.sidebar.selectbox("Debtor? (0: No, 1: Yes)", [0, 1])
    tuition = st.sidebar.selectbox("Tuition Fees Up to Date? (0: No, 1: Yes)", [0, 1])

    # Feature Engineering
    total_enrolled = sem1_enrolled + sem2_enrolled
    total_approved = sem1_approved + sem2_approved
    total_approved_rate = total_approved / total_enrolled if total_enrolled > 0 else 0
    academic_avg_grade = (sem1_grade + sem2_grade) / 2
    financial_risk = 1 if (debtor == 1 or tuition == 0) else 0

    data = {
        'Curricular_units_1st_sem_approved': sem1_approved,
        'Curricular_units_1st_sem_grade': sem1_grade,
        'Curricular_units_2nd_sem_approved': sem2_approved,
        'Curricular_units_2nd_sem_grade': sem2_grade,
        'Age_at_enrollment': age,
        'Scholarship_holder': scholarship,
        'Total_Approved_Rate': total_approved_rate,
        'Academic_Avg_Grade': academic_avg_grade,
        'Financial_Risk': financial_risk
    }
    return pd.DataFrame(data, index=[0])

input_df = user_input_features()

# --- MAIN PAGE ---
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Hasil Prediksi")
    
    # Menyesuaikan urutan kolom agar sesuai model
    input_df = input_df[saved_columns]
    
    prediction = model.predict(input_df)
    pred_proba = model.predict_proba(input_df)
    
    status_labels = ["Dropout", "Enrolled", "Graduate"]
    result = status_labels[prediction[0]]
    
    if result == "Dropout":
        st.error(f"Prediksi Status: **{result}**")
    elif result == "Enrolled":
        st.warning(f"Prediksi Status: **{result}**")
    else:
        st.success(f"Prediksi Status: **{result}**")
        
    st.write(f"Probabilitas Dropout: **{pred_proba[0][0]:.2%}**")

with col2:
    st.subheader("Insight Strategis")
    st.info("Berdasarkan analisis, performa Semester 2 dan Total Approved Rate adalah kunci keberlanjutan studi.")
    
    st.write("### Rekomendasi Action Items:")
    st.markdown("""
    1. **Sistem Peringatan Dini:** Mahasiswa dengan *Total Approved Rate* rendah memerlukan bimbingan intensif segera.
    2. **Fokus Intervensi:** Semester 2 adalah fase kritis. Tambahan tutorial di semester ini sangat direkomendasikan.
    3. **Dukungan Finansial:** Memantau keterlambatan biaya sebagai indikator awal masalah non-akademik.
    """)