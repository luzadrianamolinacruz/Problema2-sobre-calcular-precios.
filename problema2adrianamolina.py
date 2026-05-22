def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final aplicando un 15% de descuento
    si cumple con la categoría objetivo y supera el umbral de precio.
    """
    nombre, categoria, precio_base = producto
    
    # Lógica de negocio: Verificar condiciones para el descuento
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        precio_final = precio_base * 0.85  # Aplica el 15% de descuento
    else:
        precio_final = precio_base
        
    return precio_final

def ejecutar_gestion_menu():
    # 1. Matriz con 6 productos [Nombre, Categoría, Precio Base]
    menu = [
        ["Hamburguesa Deluxe", "Platos Fuertes", 25000],
        ["Papas Supremas", "Entradas", 12000],
        ["Limonada Cerezada", "Bebidas", 8500],
        ["Filete de Pollo", "Platos Fuertes", 18000],
        ["Flan de la Casa", "Postres", 7000],
        ["Malteada de Oreo", "Bebidas", 14000]
    ]
    
    # Parámetros de la promoción
    categoria_promo = "Bebidas"
    umbral_precio_promo = 10000
    
    print("--- REPORTE DE PROMOCIONES DEL MENÚ ---")
    print(f"Promoción: 15% desc. en {categoria_promo} con precio mayor a ${umbral_precio_promo}\n")
    print(f"{'Producto':<25} | {'Categoría':<15} | {'Precio Base':<12} | {'Precio Final':<12}")
    print("-" * 72)
    
    # 2. Procesar la matriz y mostrar la salida
    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(producto, categoria_promo, umbral_precio_promo)
        
        # Formatear la salida
        print(f"{nombre:<25} | {categoria:<15} | ${precio_base:<11,.0f} | ${precio_final:<11,.0f}")

if __name__ == "__main__":
    ejecutar_gestion_menu()