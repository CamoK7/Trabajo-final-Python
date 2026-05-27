# Problema 2 - Gestion de precios del menu de restaurante
# Curso: Fundamentos de Programacion - Codigo: 213022
# Fase 5 - Evaluacion Final POA

# Funcion que calcula el precio final de un producto
def calcular_precio_final(precio_base, categoria):
    categoria_objetivo = "Platos Principales"
    umbral = 20000
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * 0.15)
    else:
        precio_final = precio_base
    return precio_final

# Matriz con los productos del menu: [Nombre, Categoria, Precio Base]
menu = [
    ["Hamburguesa Clasica",  "Platos Principales", 25000],
    ["Ensalada Cesar",       "Entradas",           18000],
    ["Lomo de Res",          "Platos Principales", 45000],
    ["Jugo Natural",         "Bebidas",             8000],
    ["Brownie con Helado",   "Postres",            15000],
    ["Pollo a la Plancha",   "Platos Principales", 32000],
]

# Recorrer la matriz y mostrar los precios
print("------ Menu del Restaurante con Promocion ------")
print()

for i in range(len(menu)):
    nombre      = menu[i][0]
    categoria   = menu[i][1]
    precio_base = menu[i][2]

    precio_final = calcular_precio_final(precio_base, categoria)

    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", precio_final)
    print("--------------------------------")
