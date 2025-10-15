EDA — Marketing Bancario (Portugal)

1) Objetivo y contexto
Análisis exploratorio de datos (EDA) de campañas de marketing telefónico de un banco portugués. El objetivo es:
- Evaluar la calidad de los datos y limpiarlos.
- Describir variables y segmentaciones relevantes.
- Visualizar patrones (duración, nº de contactos, temporalidad).
- Dejar un flujo **reproducible** en Python con informe y gráficos.

2) Datos utilizados (fuentes y campos clave)

Fuentes (en `Data/Raw/`):
- `bank-additional.csv` (principal, campañas y resultado `y`).
- `customer-details.xlsx` (opcional, 3 hojas con demografía/comportamiento).

Campos clave — `bank-additional.csv`:
`age`, `job`, `marital`, `education`, `default`, `housing`, `loan`,
`contact`, `duration`, `campaign`, `pdays`, `previous`, `poutcome`,
`emp.var.rate`, `cons.price.idx`, `cons.conf.idx`, `euribor3m`, `nr.employed`,
`y` (objetivo), y si están: `date`, `contact_month`, `contact_year`, `id_`.

Campos clave — `customer-details.xlsx`:
`ID`, `Income`, `Kidhome`, `Teenhome`, `NumWebVisitsMonth`, `Dt_Customer`.

3) Cómo reproducir

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
python -m pip install pandas numpy matplotlib openpyxl tabulate
python .\Scripts\run_all.py
Salidas en Data/Processed/ y figuras en Data/Processed/Plots/.

4) Resumen de insights (orientativos)

Tasa global de suscripción ~ 11–12%.

Duración de llamada: deciles altos muestran mayor tasa de conversión.

Nº de contactos (campaign): a partir de 3–5 contactos, la tasa tiende a bajar (posible fatiga).

Ocupación (job): student y retired por encima de la media; services/blue-collar por debajo.

Temporalidad: si existe contact_ym, se observan picos/valleys mensuales; si solo hay month, se ve el patrón sin año.

5) Estructura del proyecto

Data/
  Raw/                      # datos en bruto (entrada)
  Processed/                # salidas intermedias/finales
    Plots/                  # figuras .png
Scripts/                    # código (modular)
  run_all.py                # orquestador
  load_data.py              # carga
  clean_data.py             # limpieza/transformaciones
  merge_data.py             # integración bank+customers
  eda_analysis.py           # descriptivos+gráficos
  build_report.py           # informe+diccionario
  common.py, config.py      # utilidades/rutas
README.md
