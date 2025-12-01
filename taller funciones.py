# ==========================
# Taller de Funciones Python
# ==========================

# --------------------------
# a. Función sin parámetros ni retorno
# --------------------------
def saludar_usuario():
    print("Hola usuario, bienvenido al programa.")

saludar_usuario()

# --------------------------
# b. Función con parámetros pero sin retorno
# --------------------------
def saludar_usuario_nombre(nombre):
    print(f"Hola {nombre}, usuario bienvenido al programa.")

saludar_usuario_nombre("Juan")

# --------------------------
# c. Función calcular IVA (retorna el IVA)
# --------------------------
def calcular_iva(venta):
    return venta * 0.19

# Ejemplo con valor fijo
print("IVA de 100000:", calcular_iva(100000))

# --------------------------
# d. Programa que calcula IVA (input obligatorio)
# --------------------------
subtotal = float(input("Ingresa el subtotal de la compra: "))
iva = calcular_iva(subtotal)
print(f"El valor del IVA es: {iva}")

# --------------------------
# e. Función calcular total
# --------------------------
def calcular_total(subtotal, iva):
    return subtotal + iva

total_pagar = calcular_total(subtotal, iva)
print(f"El total a pagar es: {total_pagar}")

# --------------------------
# 0. Sumar tres números (valores fijos)
# --------------------------
def sumar_tres_numeros(a, b, c):
    return a + b + c

resultado = sumar_tres_numeros(10, 20, 30)
print(f"La suma de los tres números (fijos) es: {resultado}")

# --------------------------
# 1. Sumar tres números ingresados por el usuario (input obligatorio)
# --------------------------
num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))
num3 = float(input("Ingresa el tercer número: "))
resultado = sumar_tres_numeros(num1, num2, num3)
print(f"La suma de los tres números ingresados es: {resultado}")

# --------------------------
# 2. Gastos de pasajes (valores fijos)
# --------------------------
def calcular_gastos_pasajes(gastos):
    return sum(gastos)

gastos_semanales = [5000, 7000, 6000, 4000, 3000, 2000]
total_gastado = calcular_gastos_pasajes(gastos_semanales)
print(f"Total gastado en pasajes: {total_gastado}")

# --------------------------
# 3. Total de venta (valores fijos)
# --------------------------
def calcular_total_venta(precio_unitario, cantidad):
    return precio_unitario * cantidad

total_venta = calcular_total_venta(15000, 3)
print(f"Total de la venta: {total_venta}")

# --------------------------
# 4. Ganancia obtenida (valores fijos)
# --------------------------
def calcular_ganancia(costo_unitario, precio_venta):
    return precio_venta - costo_unitario

ganancia_obtenida = calcular_ganancia(12000, 15000)
print(f"Ganancia obtenida por unidad: {ganancia_obtenida}")

# --------------------------
# 5. Nómina (input obligatorio)
# --------------------------
valor_hora = float(input("Ingresa el valor por hora: "))
horas_trabajadas = float(input("Ingresa la cantidad de horas trabajadas: "))
deduccion_fondo = float(input("Ingresa deducción del fondo: "))
otras_deducciones = float(input("Ingresa otras deducciones: "))
activo = input("¿El empleado está activo? (si/no): ").lower() == "si"

def calcular_nomina(valor_hora, horas_trabajadas, deduccion_fondo, otras_deducciones, activo):
    if activo:
        total_bruto = valor_hora * horas_trabajadas
        total_deducciones = deduccion_fondo + otras_deducciones
        return total_bruto - total_deducciones
    else:
        return 0

total_nomina = calcular_nomina(valor_hora, horas_trabajadas, deduccion_fondo, otras_deducciones, activo)
print(f"Total a pagar en la nómina: {total_nomina}")

# --------------------------
# 6. Precio con descuento (valores fijos)
# --------------------------
def calcular_descuento(precio_original, porcentaje_descuento):
    return precio_original - (precio_original * porcentaje_descuento / 100)

precio_con_descuento = calcular_descuento(200000, 10)
print(f"Precio con descuento: {precio_con_descuento}")

# --------------------------
# 7. Saldo final del inventario (valores fijos)
# --------------------------
def calcular_saldo_final(saldo_inicial, cantidades_compradas, cantidades_vendidas, cantidad_dada_de_baja):
    return saldo_inicial + cantidades_compradas - (cantidades_vendidas + cantidad_dada_de_baja)

saldo_final = calcular_saldo_final(100, 50, 30, 10)
print(f"Saldo final del inventario: {saldo_final}")

# --------------------------
# Función llamada (valores fijos)
# --------------------------
def llamada(mensaje):
    print("Cordial saludo")
    print("Bienvenido")
    print(mensaje)

llamada("Elegiste la opción 1")

# --------------------------
# Función calcular altura (valores fijos)
# --------------------------
def calcularAltura(altura):
    if altura >= 190:
        print("Eres alto")
    else:
        print("Eres bajito")

calcularAltura(185)
