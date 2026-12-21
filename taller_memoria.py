
TAM_MEMORIA = 32

procesos = [
    ("P1", 0, 5, 6),
    ("P2", 1, 3, 6),
    ("P3", 2, 5, 8),
    ("P4", 3, 1, 7),
    ("P5", 4, 2, 7),
    ("P6", 5, 2, 5)
]


def primer_ajuste(lista, kb, puntero):
    for inicio, tam in lista:
        if tam >= kb:
            return inicio
    return None


def mejor_ajuste(lista, kb, puntero):
    elegido = None
    menor = None

    for inicio, tam in lista:
        if tam >= kb:
            if menor is None or tam < menor:
                elegido = inicio
                menor = tam

    return elegido


def siguiente_ajuste(lista, kb, puntero):
    despues = []
    antes = []

    for inicio, tam in lista:
        if inicio + tam > puntero:
            despues.append((inicio, tam))
        else:
            antes.append((inicio, tam))

    for inicio, tam in despues + antes:
        if tam >= kb:
            return inicio

    return None


def simular(algoritmo, nombre):
    memoria = ["."] * TAM_MEMORIA

    # Obstaculos permanentes
    memoria[6:8] = ["#", "#"]
    memoria[21:23] = ["#", "#"]

    cola = []
    activos = []
    pendientes = procesos.copy()
    puntero = 0
    t = 0

    print("\n", nombre)
    print(" t  01234567890123456789012345678901  libre  espera  que paso")

    while pendientes or cola or activos:

        eventos = []

        # 1. Liberar procesos terminados
        for proceso in activos[:]:
            nombre_p, fin, inicio, kb = proceso

            if fin == t:
                memoria[inicio:inicio + kb] = ["."] * kb
                activos.remove(proceso)
                eventos.append(f"sale {nombre_p}")

        # 2. Agregar procesos que llegan
        for proceso in pendientes[:]:
            nombre_p, llegada, duracion, kb = proceso

            if llegada == t:
                cola.append(proceso)
                pendientes.remove(proceso)
                eventos.append(f"llega {nombre_p}")

        # 3. Intentar asignar los procesos de la cola
        for proceso in cola[:]:
            nombre_p, llegada, duracion, kb = proceso

            # Obtener huecos disponibles
            huecos = []
            i = 0

            while i < TAM_MEMORIA:
                if memoria[i] == ".":
                    inicio = i

                    while i < TAM_MEMORIA and memoria[i] == ".":
                        i += 1

                    huecos.append((inicio, i - inicio))
                else:
                    i += 1

            inicio = algoritmo(huecos, kb, puntero)

            if inicio is not None:
                memoria[inicio:inicio + kb] = [nombre_p[-1]] * kb
                activos.append((nombre_p, t + duracion, inicio, kb))
                cola.remove(proceso)

                if algoritmo == siguiente_ajuste:
                    puntero = (inicio + kb) % TAM_MEMORIA

                eventos.append(f"entra {nombre_p} en {inicio}-{inicio + kb - 1}")

        # 4. Imprimir estado
        libres = memoria.count(".")
        espera = ", ".join(p[0] for p in cola) or "-"

        print(
            f"{t:2}  {''.join(memoria)}  "
            f"{libres:2} KB  {espera:6}  "
            f"{'; '.join(eventos) or 'sin cambios'}"
        )

        t += 1


simular(primer_ajuste, "PRIMER AJUSTE")
simular(mejor_ajuste, "MEJOR AJUSTE")
simular(siguiente_ajuste, "SIGUIENTE AJUSTE")
