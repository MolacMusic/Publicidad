# Tarea de Algoritmos y Estructuras de Datos - Unidad 5
# Problema de optimización de presupuesto: Voraz (Greedy) vs Programación Dinámica (Mochila 0/1)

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


# PD: O(n * presupuesto) en tiempo y espacio
def mejor_inversion(campanas, presupuesto):
    n = len(campanas)
    
    # 1. Definición del estado y construcción de la tabla:
    # dp[i][w] representa el retorno máximo considerando un subconjunto de las primeras 'i' campañas
    # disponiendo de una capacidad o presupuesto de exactamente 'w'.
    # Las dimensiones son (n + 1) filas x (presupuesto + 1) columnas.
    # Los casos base (fila 0: 0 campañas, y columna 0: presupuesto 0) se inicializan en 0.
    dp = [[0] * (presupuesto + 1) for _ in range(n + 1)]

    # Llenado de la tabla mediante la relación de recurrencia (decisión incluir / excluir)
    for i in range(1, n + 1):
        nombre, costo, retorno = campanas[i - 1]
        for w in range(presupuesto + 1):
            if costo > w:
                # Si el costo supera el presupuesto disponible 'w', no se puede incluir la campaña
                dp[i][w] = dp[i - 1][w]
            else:
                # Se decide la mejor opción: no incluirla (dp[i-1][w]) o incluirla (retorno + dp[i-1][w - costo])
                dp[i][w] = max(dp[i - 1][w], retorno + dp[i - 1][w - costo])

    # El valor óptimo global se encuentra en la última celda de la tabla
    retorno_maximo = dp[n][presupuesto]

    # 2. Reconstrucción de la solución hacia atrás:
    # Empezamos desde la celda final dp[n][presupuesto] para rastrear qué decisiones produjeron el cambio.
    w = presupuesto
    elegidas = []
    for i in range(n, 0, -1):
        # Si dp[i][w] != dp[i-1][w], significa que la campaña 'i' fue elegida e incrementó el retorno
        if dp[i][w] != dp[i - 1][w]:
            nombre, costo, retorno = campanas[i - 1]
            elegidas.append(nombre)
            w -= costo  # Se descuenta el costo de la campaña seleccionada

    # Se invierte la lista para conservar el orden original en el que aparecen las campañas
    elegidas.reverse()

    return retorno_maximo, elegidas


# 3. Bloque principal de ejecución y comparación frente a frente
if __name__ == "__main__":
    # Ejecución del enfoque Greedy
    retorno_greedy, elegidas_greedy = inversion_greedy(campanas, presupuesto)
    
    # Ejecución del enfoque de Programación Dinámica
    retorno_pd, elegidas_pd = mejor_inversion(campanas, presupuesto)

    print("=== Comparación Frente a Frente: Greedy vs Programación Dinámica ===")
    print(f"Método: Algoritmo Voraz (Greedy)")
    print(f"  - Campañas elegidas: {elegidas_greedy}")
    print(f"  - Retorno total: ${retorno_greedy} mil USD\n")

    print(f"Método: Programación Dinámica (Mochila 0/1)")
    print(f"  - Campañas elegidas: {elegidas_pd}")
    print(f"  - Retorno total: ${retorno_pd} mil USD\n")

    diferencia = retorno_pd - retorno_greedy
    print(f"La empresa gana {diferencia} mil dólares más con PD.")
