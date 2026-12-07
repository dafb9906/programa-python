
# Fase 5 - Evaluación Final POA
# Problema 3 - Sistema de abastecimiento de productos

# Datos de los productos registrados
productos = [
    [201, "Cuadernos", 12, 35],
    [202, "Lapiceros", 40, 25],
    [203, "Carpetas", 8, 20],
    [204, "Borradores", 15, 30],
    [205, "Marcadores", 22, 22],
]

# Funcion para calcular los productos faltantes
def revisar_existencias(datos):
    faltantes = []

    for registro in datos:
        referencia = registro[0]
        producto = registro[1]
        disponible = registro[2]
        requerido = registro[3]

        pedido = max(0, requerido - disponible)

        faltantes.append([producto, pedido])

    return faltantes


# Consultar inventario
resultado = revisar_existencias(productos)

# Presentar informe
print("======================================")
print("       INFORME DE ABASTECIMIENTO      ")
print("======================================")

for elemento in resultado:
    nombre_producto = elemento[0]
    unidades = elemento[1]

    if unidades > 0:
        print(f"{nombre_producto}: solicitar {unidades} unidades")
    else:
        print(f"{nombre_producto}: inventario suficiente")

print("================================")
print("Consulta de inventario finalizada.")
