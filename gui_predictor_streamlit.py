import streamlit as st
import pandas as pd
import os
from pycaret.regression import load_model, predict_model
import matplotlib.pyplot as plt

st.set_page_config(page_title='Calculator Risc PyCaret', layout='wide')
st.title('Calculator Risc PyCaret')

# Citește variantele posibile din train.csv
train = pd.read_csv('data/train.csv')

FEATURES = [
    'road_type', 'num_lanes', 'curvature', 'speed_limit', 'lighting', 'weather',
    'road_signs_present', 'public_road', 'time_of_day', 'holiday', 'school_season', 'num_reported_accidents'
]

MODEL_PATH = 'best_accident_risk_model.pkl'

model = None
if os.path.exists(MODEL_PATH):
    try:
        model = load_model('best_accident_risk_model')
    except Exception as e:
        st.error(f"Eroare la încărcarea modelului PyCaret: {e}")
else:
    st.warning(f"Modelul PyCaret nu a fost găsit la {MODEL_PATH}")

CATEGORICAL = ['road_type', 'lighting', 'weather', 'time_of_day']
BOOL = ['road_signs_present', 'public_road', 'holiday', 'school_season']
NUMERIC = ['num_lanes', 'curvature', 'speed_limit', 'num_reported_accidents']

dropdown_values = {col: sorted(train[col].dropna().unique()) for col in CATEGORICAL + BOOL}

def calculeaza_risc(valori):
    df = pd.DataFrame([valori])
    for col in BOOL:
        df[col] = df[col].map({'True': True, 'False': False, True: True, False: False, '1': True, '0': False}).fillna(False)
    for col in NUMERIC:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    if model is not None:
        try:
            rezultat = predict_model(model, data=df)
            risc = rezultat['prediction_label'].iloc[0]
            return risc
        except Exception as e:
            st.error(f"Eroare la predicție: {e}")
            return -1
    else:
        return -1

with st.form('form_risc'):
    valori = {}
    cols = st.columns(2)
    for idx, cauza in enumerate(FEATURES):
        if cauza in CATEGORICAL + BOOL:
            valori[cauza] = cols[idx % 2].selectbox(cauza, dropdown_values[cauza], key=cauza)
        elif cauza == 'curvature':
            valori[cauza] = cols[idx % 2].number_input(cauza, value=0.0, step=0.01, format="%.2f", key=cauza)
        else:
            valori[cauza] = cols[idx % 2].number_input(cauza, value=0, step=1, key=cauza)
    submitted = st.form_submit_button('Calculează risc')

if submitted:
    risc = calculeaza_risc(valori)
    if risc == -1:
        st.error('Nu s-a putut calcula riscul. Verifică modelul și datele introduse.')
    else:
        st.success(f'Risc calculat: {risc:.2f}')
