import pandas as pd
import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt

# 1. Descargar datos del dólar
data = yf.download("CLP=X", start="2015-01-01")

# 2. Quedarse solo con el precio de cierre
data = data[['Close']]
data.rename(columns={'Close': 'USDCLP'}, inplace=True)

# 3. Calcular retornos (cambios porcentuales)
data['Return'] = data['USDCLP'].pct_change()

# 4. Limpiar datos extremos (errores)
data = data[(data['Return'] < 0.1) & (data['Return'] > -0.1)]

# 5. Eliminar valores vacíos
data.dropna(inplace=True)

# 6. Crear figura con 2 gráficos
plt.figure(figsize=(10,8))

# Gráfico 1: Retornos en el tiempo
plt.subplot(2,1,1)
plt.plot(data['Return'])
plt.title("Retornos del USD/CLP")

# Gráfico 2: Histograma de retornos
plt.subplot(2,1,2)
plt.hist(data['Return'], bins=50)
plt.title("Distribución de retornos")

# Ajuste visual
plt.tight_layout()

# Mostrar ambos gráficos juntos
plt.show()