def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Verificar categoría y umbral de precio
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        # Mantener el precio base si no se cumplen las condiciones
        precio_final = precio_base
        
    return precio_final

def main():
    # 8 productos de diversas categorías
    # [Nombre del Producto, Categoría, Precio Base]
    menu = [
        ["bandeja paisa", "Platos Principales", 20000],
        ["sancocho ", "Platos Principales", 14000],
        ["Spaghetti", "Platos Principales", 10000],
        ["Ensalada", "Entrantes", 3000],
        ["Sopa de Tomate", "Entrantes", 5000],
        ["Pastel de Chocolate", "Postres", 9000],
        ["Helado de Vainilla", "Postres", 3000],
        ["Cerveza", "Bebidas", 3500]
    ]

    # Parámetros de la promoción 
    categoria_promocion = "Platos Principales"
    umbral_promocion = 11000

    # Requisito 4: Salida formateada
    print(f"--- PROMOCIÓN ACTIVA ---")
    print(f"15% de descuento en la categoría '{categoria_promocion}' para precios mayores a ${umbral_promocion}\n")
    
    # Encabezado de la tabla
    print(f"{'Nombre del Producto':<25} | {'Categoría':<20} | {'Precio Base':<15} | {'Precio Final':<15}")
    print("-" * 85)

    # Procesar cada producto
    for producto in menu:
      
        precio_final = calcular_precio_final(producto, categoria_promocion, umbral_promocion)
        
        # Mostrar resultados
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        print(f"{nombre:<25} | {categoria:<20} | ${precio_base:<14.2f} | ${precio_final:<14.2f}")

if __name__ == "__main__":
    main()