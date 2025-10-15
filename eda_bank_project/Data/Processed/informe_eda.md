# Informe EDA — Bank Marketing

- Filas (merged): **43000**

- Columnas: **31**

- Tasa global de suscripción (y_bool=1): **11.27%**


---


## % de nulos por columna (Top 15)

| columna        |   % nulos |
|:---------------|----------:|
| date           |    100    |
| pdays          |     96.31 |
| euribor3m      |     21.53 |
| default        |     20.89 |
| age            |     11.91 |
| education      |      4.2  |
| housing        |      2.39 |
| loan           |      2.39 |
| cons.price.idx |      1.1  |
| job            |      0.8  |
| marital        |      0.2  |
| campaign       |      0    |
| previous       |      0    |
| duration       |      0    |
| contact        |      0    |



## Top ocupaciones por conteo

| job           |   conteo |
|:--------------|---------:|
| admin.        |    10873 |
| blue-collar   |     9654 |
| technician    |     7026 |
| services      |     4162 |
| management    |     3050 |
| retired       |     1790 |
| entrepreneur  |     1522 |
| self-employed |     1489 |
| housemaid     |     1123 |
| unemployed    |     1063 |



## Top ocupaciones por tasa de suscripción

| job           |   tasa_% |
|:--------------|---------:|
| student       |    31.34 |
| retired       |    25.2  |
| unemployed    |    14.39 |
| admin.        |    13.01 |
| management    |    11.21 |
| technician    |    10.85 |
| self-employed |    10.81 |
| housemaid     |     9.88 |
| entrepreneur  |     8.28 |
| services      |     8.07 |



## Tasa por decil de duración de llamada

| decil_duracion   |   tasa_% |
|:-----------------|---------:|
| (-0.001, 59.0]   |     0    |
| (59.0, 89.0]     |     1    |
| (89.0, 116.0]    |     2.72 |
| (116.0, 146.0]   |     3.73 |
| (146.0, 179.0]   |     6.2  |
| (179.0, 221.0]   |     8.45 |
| (221.0, 279.0]   |    11.39 |
| (279.0, 367.0]   |    13.27 |
| (367.0, 549.0]   |    20.03 |
| (549.0, 4918.0]  |    46.09 |



## Tasa por buckets de `campaign`

| bucket_campaign   |   tasa_% |
|:------------------|---------:|
| (-0.001, 1.0]     |    13.02 |
| (1.0, 2.0]        |    11.48 |
| (2.0, 3.0]        |    10.82 |
| (3.0, 5.0]        |     8.59 |
| (5.0, 10.0]       |     6.4  |
| (10.0, 50.0]      |     2.99 |



## Contactos por mes (sin año)

| month   |   contactos |
|:--------|------------:|
| jan     |        1308 |
| feb     |        1269 |
| mar     |        1406 |
| apr     |        1356 |
| may     |        1325 |
| jun     |        1321 |
| jul     |        1277 |
| aug     |        1322 |
| sep     |        1330 |
| oct     |        1355 |
| nov     |        1299 |
| dec     |        1390 |

