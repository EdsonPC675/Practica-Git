from ciudads import ciudades

codigo = int(input("Introduce el código postal: "))

encontrado = False

for ciudad, datos in ciudades.items():
    if datos["codigo_postal"] == codigo:
        print(f"El código postal {codigo} corresponde a {ciudad}.")
        encontrado = True

if not encontrado:
    print("Código postal no encontrado.")
