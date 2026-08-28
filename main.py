import os
os.system("cls")

print("=====================================")
print("      REGISTRO DE GUERRERO Z")
print("=====================================")

nombre = input("Nombre\n")
edad = int(input("Edad\n"))

print("Selecciona tu raza:")
print("1. Sayayin")
print("2. Namekiano")
print("3. Humano")
print("4. Androide")
opcion_raza = int(input("Opción\n"))

poder_base = int(input("Ingrese Nivel poder base\n"))

raza_nombre = ""
transformacion = "Ninguna"
poder_final = poder_base

if opcion_raza == 1:
    raza_nombre = "Sayayin"
    if poder_base < 1000:
        transformacion = "Sin transformacion"
        poder_final = poder_base
    elif poder_base == 4999:
        transformacion = "Super Sayayin"
        poder_final = poder_base * 2
    elif poder_base == 9999:
        transformacion = "Super Sayayin 2"
        poder_final = poder_base * 3
    else:
        if edad < 18:
            transformacion = "Super Sayayin 2"
            poder_final = poder_base * 3
        else:
            transformacion = "Super Sayayin 3"
            poder_final = poder_base * 4

elif opcion_raza == 2:
    raza_nombre = "Namekiano"
    if poder_base < 2000:
        poder_final = poder_base
    elif poder_base <= 7999: 
        poder_final = poder_base * 2
    else:
        poder_final = poder_base * 3

    if edad > 100:
        poder_final = poder_base + 1000

elif opcion_raza == 3:
    raza_nombre = "Humano"
    if poder_base < 1000:
        poder_final = poder_base
    elif poder_base <= 2999:
        poder_final = poder_base * 2
    else:
        poder_final = poder_base * 3

    if edad > 30:
        poder_final = poder_final + 500

elif opcion_raza == 4:
    raza_nombre = "Androide"
    if poder_base < 5000:
        poder_final = poder_base + 1000
    elif poder_base <= 9999:
        poder_final = poder_base + 2000
    else:
        poder_final = poder_base + 5000

if poder_final < 1000:
    rango = "Novato"
elif poder_final <= 4999:
    rango = "Guerrero"
elif poder_final <= 9999:
    rango = "Guerrero Élite"
elif poder_final <= 19999:
    rango = "Guerrero Z"
else:
    rango = "Leyenda"

if edad >= 16 and poder_final >= 1000:
    estado = "APTO PARA COMBAITR"
else:
    estado = "NO APTO PARA COMBATIR"

print("=====================================")
print("          RESULTADO")
print("=====================================")
print("Guerrero:", nombre)
print("Edad:", edad)
print("Raza:", raza_nombre)


if opcion_raza == 1:
    print("Transformación:", transformacion)

print("Poder base:", poder_base)
print("Poder final:", poder_final)
print("Rango:", rango)
print("Estado:", estado)
print("=====================================")

