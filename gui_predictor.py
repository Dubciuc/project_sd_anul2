
# Interfață completă cu toate cauzele din train.csv și integrare CatBoost

# Interfață cu model PyCaret

import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
import os
from pycaret.regression import load_model, predict_model
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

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
        print(f"Eroare la încărcarea modelului PyCaret: {e}")
else:
    print(f"Modelul PyCaret nu a fost găsit la {MODEL_PATH}")

CATEGORICAL = ['road_type', 'lighting', 'weather', 'time_of_day']
BOOL = ['road_signs_present', 'public_road', 'holiday', 'school_season']
NUMERIC = ['num_lanes', 'curvature', 'speed_limit', 'num_reported_accidents']

# Extrage variantele unice pentru dropdown
dropdown_values = {col: sorted(train[col].dropna().unique()) for col in CATEGORICAL + BOOL}

def calculeaza_risc(valori):
    df = pd.DataFrame([valori])
    for col in BOOL:
        df[col] = df[col].map({'True': True, 'False': False, True: True, False: False, '1': True, '0': False}).fillna(False)
    for col in ['num_lanes', 'curvature', 'speed_limit', 'num_reported_accidents']:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    if model is not None:
        try:
            rezultat = predict_model(model, data=df)
            # PyCaret pune predicția în coloana 'prediction_label'
            risc = rezultat['prediction_label'].iloc[0]
            return risc
        except Exception as e:
            print(f"Eroare la predicție: {e}")
            return -1
    else:
        return -1


class RiskApp:
    def __init__(self, master):
        self.master = master
        master.title('Calculator Risc PyCaret')
        # Fullscreen
        master.attributes('-fullscreen', True)
        # Stilizare modernă
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TLabel', font=('Segoe UI', 16), padding=8)
        style.configure('TButton', font=('Segoe UI', 16), padding=8)
        style.configure('TCombobox', font=('Segoe UI', 16))
        style.configure('TEntry', font=('Segoe UI', 16))

        self.entries = {}
        self.frame = ttk.Frame(master, padding=30)
        self.frame.pack(expand=True)
        for idx, cauza in enumerate(FEATURES):
            ttk.Label(self.frame, text=cauza).grid(row=idx, column=0, sticky='e', pady=4)
            if cauza in CATEGORICAL + BOOL:
                combo = ttk.Combobox(self.frame, values=dropdown_values[cauza], state='readonly', width=22)
                combo.grid(row=idx, column=1, pady=4, padx=8)
                self.entries[cauza] = combo
            else:
                entry = ttk.Entry(self.frame, width=25)
                entry.grid(row=idx, column=1, pady=4, padx=8)
                self.entries[cauza] = entry
        self.calc_btn = ttk.Button(self.frame, text='Calculează risc', command=self.calculeaza)
        self.calc_btn.grid(row=len(FEATURES), column=0, columnspan=2, pady=16)

        # Buton de ieșire din fullscreen
        self.exit_btn = ttk.Button(self.frame, text='Ieșire fullscreen', command=self.exit_fullscreen)
        self.exit_btn.grid(row=len(FEATURES)+1, column=0, columnspan=2, pady=8)

        # Placeholder pentru grafic
        self.grafic_canvas = None

    def exit_fullscreen(self):
        self.master.attributes('-fullscreen', False)

    def calculeaza(self):
        valori = {}
        for cauza in FEATURES:
            val = self.entries[cauza].get()
            valori[cauza] = val
        # Verifică dacă toate opțiunile sunt completate
        if any(v == '' for v in valori.values()):
            messagebox.showwarning('Atenție', 'Completează toate câmpurile pentru a genera graficul!')
            return
        risc = calculeaza_risc(valori)
        if risc == -1:
            messagebox.showerror('Eroare', 'Nu s-a putut calcula riscul. Verifică modelul și datele introduse.')
        else:
            messagebox.showinfo('Rezultat', f'Risc calculat: {risc:.2f}')
            self.afiseaza_grafic(valori, risc)

    def afiseaza_grafic(self, valori, risc):
        # Șterge graficul anterior dacă există
        if self.grafic_canvas:
            self.grafic_canvas.get_tk_widget().destroy()
        # Pregătește datele pentru grafic
        labels = list(valori.keys())
        values = [str(valori[k]) for k in labels]
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.barh(labels, [1]*len(labels), color='skyblue', edgecolor='black')
        for i, v in enumerate(values):
            ax.text(1.01, i, v, va='center', fontsize=12)
        ax.set_xlim(0, 1.2)
        ax.set_xticks([])
        ax.set_title(f'Valori introduse | Risc calculat: {risc:.2f}', fontsize=14)
        ax.set_ylabel('Caracteristici')
        ax.set_xlabel('')
        plt.tight_layout()
        # Integrează graficul în Tkinter
        self.grafic_canvas = FigureCanvasTkAgg(fig, master=self.frame)
        self.grafic_canvas.draw()
        self.grafic_canvas.get_tk_widget().grid(row=0, column=3, rowspan=len(FEATURES)+2, padx=30, pady=10)
        plt.close(fig)

if __name__ == '__main__':
    root = tk.Tk()
    app = RiskApp(root)
    root.mainloop()
