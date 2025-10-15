# Diccionario de datos

| columna | dtype | % nulos | ejemplos | descripción |
|:--|:--|--:|:--|:--|
| age | float64 | 11.91 | 57.0, 37.0, 40.0, 56.0, 45.0 | Edad del cliente |
| job | object | 0.8 | housemaid, services, services, admin., services | Ocupación |
| marital | object | 0.2 | MARRIED, SINGLE, DIVORCED | Estado civil |
| education | object | 4.2 | basic.4y, high.school, basic.6y, basic.9y, professional.course | Nivel educativo |
| default | object | 20.89 | unknown | Historial de impago (True/False/unknown) |
| housing | object | 2.39 | unknown | Tiene hipoteca (True/False/unknown) |
| loan | object | 2.39 | unknown | Tiene préstamo personal (True/False/unknown) |
| contact | object | 0.0 | telephone, cellular | Método de contacto |
| duration | int64 | 0.0 | 261, 149, 226, 151, 307 | Duración de la última llamada (s) |
| campaign | int64 | 0.0 | 1, 1, 1, 1, 1 | # contactos en esta campaña |
| pdays | float64 | 96.31 | 6.0, 4.0, 4.0, 3.0, 4.0 | Días desde último contacto previo (NaN si no hubo) |
| previous | int64 | 0.0 | 0, 1, 2, 3, 4 | # contactos previos |
| poutcome | object | 0.0 | NONEXISTENT, FAILURE, SUCCESS | Resultado de campaña anterior |
| emp.var.rate | float64 | 0.0 | 1.1, 1.4, -0.1, -0.2, -1.8 | Tasa de variación del empleo |
| cons.price.idx | float64 | 1.1 | 93.994, 93.994, 93.994, 93.994, 93.994 | Índice de precios al consumidor |
| cons.conf.idx | float64 | 0.0 | -36.4, -36.4, -36.4, -36.4, -36.4 | Índice de confianza del consumidor |
| euribor3m | float64 | 21.53 | 4.857, 4.857, 4.857, 4.857, 4.857 | Euríbor 3 meses |
| nr.employed | float64 | 0.0 | 5191.0, 5191.0, 5191.0, 5191.0, 5191.0 | # empleados |
| y | object | 0.0 | no, yes | Objetivo original (yes/no) |
| date | float64 | 100.0 |  | Fecha del contacto (si existe) |
| latitude | float64 | 0.0 | 41.495, 34.601, 34.939, 49.041, 38.033 |  |
| longitude | float64 | 0.0 | -71.233, -83.923, -94.847, -70.308, -104.463 |  |
| id_ | object | 0.0 | 089b39d8-e4d0-461b-87d4-814d71e0e079, e9d37224-cb6f-4942-98d7-46672963d097, 3f9f49b5-e410-4948-bf6e-f9244f04918b, 9991fafb-4447-451a-8be2-b0df6098d13e, eca60b76-70b6-4077-80ba-bc52e8ebb0eb | ID campaña |
| y_bool | bool | 0.0 | False, True | Objetivo binario |
| Income | int64 | 0.0 | 161770, 85477, 147233, 121393, 63164 | Ingreso anual (excel) |
| Kidhome | int64 | 0.0 | 1, 0, 2 | # niños en hogar (excel) |
| Teenhome | int64 | 0.0 | 0, 1, 2 | # adolescentes en hogar (excel) |
| Dt_Customer | object | 0.0 | 2012-04-04, 2012-12-30, 2012-02-02, 2012-12-21, 2012-06-20 |  |
| NumWebVisitsMonth | int64 | 0.0 | 29, 7, 5, 29, 20 | Visitas web/mes (excel) |
| ID | object | 0.0 | 089b39d8-e4d0-461b-87d4-814d71e0e079, e9d37224-cb6f-4942-98d7-46672963d097, 3f9f49b5-e410-4948-bf6e-f9244f04918b, 9991fafb-4447-451a-8be2-b0df6098d13e, eca60b76-70b6-4077-80ba-bc52e8ebb0eb | ID cliente (excel) |
| source_sheet | int64 | 0.0 | 2012, 2013, 2014 |  |