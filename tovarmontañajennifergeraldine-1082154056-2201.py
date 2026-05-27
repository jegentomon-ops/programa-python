# Matriz de artículos
inventario = [
    [101, "Cuadernos", 15, 20],
    [102, "Lapices", 30, 25],
    [103, "Borradores", 8, 15],
    [104, "Marcadores", 12, 12],
    [105, "Colores", 5, 10]
]
#Función para calcular cantidad a pedir 
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
#Mostrar lista de pedidos
print("LISTA DE REABASTECIMIENTO")
print("--------------------------------")

for articulo in inventario:
    codigo=articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    print("Articulo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("--------------------------------")