import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kipas')

suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['Panas'] = fuzz.trimf(suhu.universe, [20, 40, 40])

kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['Sedang'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['Lembap'] = fuzz.trimf(kelembapan.universe, [50, 100, 100])

kipas['Lambat'] = fuzz.trimf(kipas.universe, [0, 0, 50])
kipas['Sedang'] = fuzz.trimf(kipas.universe, [25, 50, 75])
kipas['Cepat'] = fuzz.trimf(kipas.universe, [50, 100, 100])

aturan1 = ctrl.Rule(suhu['Panas'] | kelembapan['Lembap'], kipas['Cepat'])
aturan2 = ctrl.Rule(suhu['Sedang'] & kelembapan['Sedang'], kipas['Sedang'])
aturan3 = ctrl.Rule(suhu['Dingin'] & kelembapan['Kering'], kipas['Lambat'])

sistem_kontrol = ctrl.ControlSystem([aturan1, aturan2, aturan3])
simulasi_kipas = ctrl.ControlSystemSimulation(sistem_kontrol)

print("=== Sistem Pengatur Kecepatan Kipas ===")
nilai_suhu = float(input("Masukkan suhu ruangan (0 - 40 °C): "))
nilai_kelembapan = float(input("Masukkan kelembapan ruangan (0 - 100 %): "))

simulasi_kipas.input['suhu'] = nilai_suhu
simulasi_kipas.input['kelembapan'] = nilai_kelembapan
simulasi_kipas.compute()

print(f"\n=> Hasil Kecepatan Kipas: {simulasi_kipas.output['kipas']:.2f}")

suhu.view()
kelembapan.view()
kipas.view(sim=simulasi_kipas)

plt.show()