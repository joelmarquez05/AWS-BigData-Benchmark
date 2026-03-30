import matplotlib.pyplot as plt

x_valores = [1, 2, 4, 6, 8, 10, 12, 14, 16]
etiquetas = ['x1', 'x2', 'x4', 'x6', 'x8', 'x10', 'x12', 'x14', 'x16']

secuencial = [12.51, 24.69, 51.15, 74.96, 97.10, 121.89, 151.00, 174.09, 202.85]
rdd        = [26.20, 34.25, 48.82, 60.19, 74.70, 88.73, 105.35, 120.36, 133.20]
df         = [32.33, 35.97, 41.07, 52.48, 62.79, 71.35, 77.04, 82.12, 90.10]

plt.figure(figsize=(10, 6))

plt.plot(x_valores, secuencial, marker='o', label='secuencial')
plt.plot(x_valores, rdd,        marker='s', label='RDD')
plt.plot(x_valores, df,         marker='^', label='DF')

plt.xticks(x_valores, etiquetas)

plt.title('Tiempos de ejecución promediados')
plt.xlabel('Tamaño')
plt.ylabel('Tiempo')
plt.grid(True)
plt.legend()

plt.savefig('grafica_comparacion.png', dpi=300)
plt.show()
