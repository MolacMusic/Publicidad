# Tarea de Algoritmos y Estructuras de Datos - Unidad 5
# Problema de optimización de presupuesto usando el enfoque Greedy (Voraz)

# 1. Datos iniciales
# Lista de tuplas: (nombre de la campaña, costo, retorno) expresados en miles de dólares
campanas = [
    ("video en redes", 6, 30),
    ("email marketing", 5, 20),
    ("feria local", 5, 20)
]
presupuesto = 10


def inversion_greedy(campanas, presupuesto):
    # Criterio voraz (greedy): seleccionamos las campañas con mayor densidad = retorno / costo.
    # Ordenamos de mayor a menor según esta relación de beneficio por cada dólar invertido.
    campanas_ordenadas = sorted(campanas, key=lambda c: c[2] / c[1], reverse=True)
    
    retorno_total = 0
    presupuesto_restante = presupuesto
    elegidas = []

    # Recorremos las campañas ordenadas y tomamos las que se puedan pagar
    for nombre, costo, retorno in campanas_ordenadas:
        if costo <= presupuesto_restante:
            elegidas.append(nombre)
            presupuesto_restante -= costo
            retorno_total += retorno

    return retorno_total, elegidas


# 3. Bloque principal de ejecución
if __name__ == "__main__":
    retorno, elegidas = inversion_greedy(campanas, presupuesto)
    
    # Calculamos el costo total sumando los costos de las campañas que fueron elegidas
    costo_total = sum(costo for nombre, costo, retorno in campanas if nombre in elegidas)
    
    print("=== Resultado del Algoritmo Voraz (Greedy) ===")
    print(f"Campañas elegidas: {elegidas}")
    print(f"Costo total: ${costo_total} mil USD (Presupuesto inicial: ${presupuesto} mil USD)")
    print(f"Retorno total obtenido: ${retorno} mil USD")
