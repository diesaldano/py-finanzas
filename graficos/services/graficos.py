import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import pandas as pd
import os

def generar_graficos(data, nombre_archivo, output_dir='graficos'):
    os.makedirs(output_dir, exist_ok=True)

    df = pd.DataFrame(data)

    cmap = plt.get_cmap('RdYlGn')
    norm = mcolors.TwoSlopeNorm(
        vmin=df["ganancia_potencial_ars"].min(),
        vcenter=0, 
        vmax=df["ganancia_potencial_ars"].max()
    )

    fig, ax = plt.subplots(figsize=(14, 6))

    # Barras superpuestas: bruta y efectiva
    width = 2.0
    ax.bar(df['venta'] - width/2, df['ganancia_potencial_ars'], width=width, label='Ganancia bruta', color='skyblue')
    ax.bar(df['venta'] + width/2, df['ganancia_efectiva_ars'], width=width, label='Ganancia efectiva', color='seagreen')

    ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
    ax.set_title('Ganancia bruta vs efectiva por precio de venta')
    ax.set_xlabel('Precio de venta (USD)')
    ax.set_ylabel('Ganancia/Pérdida (ARS)')
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend()

    # Colorbar solo para la ganancia bruta como referencia
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    fig.colorbar(sm, ax=ax, label='Ganancia bruta (ARS)')

    output_path = os.path.join(output_dir, nombre_archivo)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

    return output_path