import matplotlib
matplotlib.use('TkAgg') 
import matplotlib.pyplot as plt

metodos = ['Original', 'Optimizado']
tiempos = [21.26, 0.0003]

plt.bar(metodos, tiempos, color=['red', 'green'])
plt.title('Comparativa de Tiempos - UNACH')
plt.show()