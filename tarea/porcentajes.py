import re
from collections import Counter

# ==========================================
# CONFIGURACIÓN
# ==========================================

ARCHIVO = "reseñas.html"

# ==========================================
# LEER ARCHIVO
# ==========================================

print("Leyendo archivo...")

with open(ARCHIVO, "r", encoding="utf-8") as archivo:
    contenido = archivo.read()

# ==========================================
# BUSCAR LAS ESTRELLAS
# ==========================================

# Busca bloques como:
# ★☆☆☆☆
# ★★☆☆☆
# ★★★☆☆
# ★★★★☆
# ★★★★★

patron = r'<div class="estrellas">\s*(★+☆*)\s*</div>'

estrellas_encontradas = re.findall(patron, contenido)

# ==========================================
# CONTAR
# ==========================================

contador = Counter()

for estrellas in estrellas_encontradas:
    cantidad = estrellas.count("★")

    if 1 <= cantidad <= 5:
        contador[cantidad] += 1

# ==========================================
# RESULTADOS
# ==========================================

total = sum(contador.values())

print("\n===================================")
print("       RESULTADO DE RESEÑAS")
print("===================================\n")

print(f"Total de reseñas encontradas: {total:,}\n")

for estrellas in range(1, 6):

    cantidad = contador[estrellas]

    if total > 0:
        porcentaje = (cantidad / total) * 100
    else:
        porcentaje = 0

    print(
        f"{estrellas} estrella(s): "
        f"{cantidad:,} reseñas "
        f"({porcentaje:.2f}%)"
    )

print("\n===================================")

# ==========================================
# VERIFICAR SI FALTAN RESEÑAS
# ==========================================

if total != 200000:
    print(
        f"\n⚠️ Aviso: se esperaban 200,000 reseñas "
        f"pero se encontraron {total:,}."
    )
else:
    print("\n✅ Se encontraron exactamente 200,000 reseñas.")