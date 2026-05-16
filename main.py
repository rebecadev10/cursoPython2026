def evaluar_aspirante(promedio, nivel):
    # Lógica de negocio centralizada
    if promedio >= 18:
        return "APROBADO"
    elif promedio >= 15 and (nivel == 1 or nivel == 2):
        return "APROBADO"
    else:
        return "RECHAZADO"

# Programa Principal
aspirantes = [
    [19, 4], # Promedio 19, Nivel 4
    [14, 1], # Promedio 14, Nivel 1
    [16, 2], # Promedio 16, Nivel 2
    [17, 5]  # Promedio 17, Nivel 5
]

print("--- RESULTADOS DE BECAS ---")
for i in range(len(aspirantes)):
    p, n = aspirantes[i]
    resultado = evaluar_aspirante(p, n)
    print(f"Aspirante {i + 1}: {resultado} (Promedio: {p}, Nivel: {n})")