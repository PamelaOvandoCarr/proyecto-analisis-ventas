import pandas as pd
import matplotlib.pyplot as plt

ventas = pd.read_csv("ventas.csv")

plt.bar(ventas["Producto"], ventas["Ventas"])
plt.title("Ventas por Producto")
plt.xlabel("Producto")
plt.ylabel("Ventas")

plt.savefig("ventas_por_producto.png")

plt.show()
