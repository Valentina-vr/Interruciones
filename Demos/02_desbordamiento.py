
"""
Demo 2: Desbordamiento Numérico - Overflow/Underflow
Demuestra cómo se manejan números que exceden la capacidad de almacenamiento
"""

import sys
import struct

def explicar_concepto():
    """Explica el concepto de desbordamiento"""
    print("="*60)
    print("DEMO: INTERRUPCIÓN POR DESBORDAMIENTO NUMÉRICO")
    print("="*60)
    print("Concepto: Cuando una operación produce un resultado")
    print("que excede la capacidad de almacenamiento del tipo de dato,")
    print("se genera una interrupción de overflow/underflow.\n")

def mostrar_limites_sistema():
    """Muestra los límites del sistema actual"""
    print("1. LÍMITES DEL SISTEMA ACTUAL:")
    print(f"   Entero máximo: {sys.maxsize:,}")
    print(f"   Entero mínimo: {-sys.maxsize-1:,}")
    print(f"   Float máximo: {sys.float_info.max}")
    print(f"   Float mínimo: {sys.float_info.min}")
    print(f"   Arquitectura: {8 * struct.calcsize('P')} bits")
    print()

def demostrar_comportamiento_python():
    """Demuestra cómo Python maneja enteros grandes"""
    print("2. COMPORTAMIENTO DE PYTHON (enteros):")
    print("   Python usa enteros de precisión arbitraria")
    print("   → No hay overflow tradicional en enteros")
    
    numero = 2 ** 100
    print(f"   2^100 = {numero:,}")
    
    numero_gigante = numero ** 10
    print(f"   (2^100)^10 = número de {len(str(numero_gigante))} dígitos")
    print("   RESULTADO: Python maneja esto automáticamente")
    print()

def simular_overflow_tradicional():
    """Simula overflow como en lenguajes como C"""
    print("3. SIMULACIÓN DE OVERFLOW (como en C/C++):")
    print("   En C, enteros de 32 bits: rango ±2,147,483,647")
    
    # Simular entero de 32 bits con límites artificiales
    MAX_INT32 = 2147483647
    MIN_INT32 = -2147483648
    
    casos = [
        ("Suma que causa overflow", MAX_INT32, 1),
        ("Multiplicación extrema", MAX_INT32, 2),
        ("Resta que causa underflow", MIN_INT32, 1)
    ]
    
    for descripcion, valor1, valor2 in casos:
        print(f"\n   📊 {descripcion}:")
        print(f"      Operandos: {valor1:,} y {valor2}")
        
        if "suma" in descripcion.lower():
            resultado_real = valor1 + valor2
            print(f"      Resultado real: {resultado_real:,}")
            # Simular comportamiento de C (wraparound)
            if resultado_real > MAX_INT32:
                overflow_simulado = resultado_real - 2**32
                print(f"      En C (overflow): {overflow_simulado:,}")
                print("      ⚠️  Interrupción de overflow detectada")
        
        elif "multiplicación" in descripcion.lower():
            resultado_real = valor1 * valor2
            print(f"      Resultado real: {resultado_real:,}")
            print(f"      En C: Overflow masivo")
            print("      ⚠️  Interrupción de overflow crítica")
        
        elif "resta" in descripcion.lower():
            resultado_real = valor1 - valor2
            print(f"      Resultado real: {resultado_real:,}")
            if resultado_real < MIN_INT32:
                print("      En C: Underflow")
                print("      ⚠️  Interrupción de underflow detectada")

def demostrar_overflow_float():
    """Demuestra overflow en números de punto flotante"""
    print("\n4. OVERFLOW EN NÚMEROS FLOTANTES:")
    
    try:
        print("   Calculando 10^400...")
        resultado = 10.0 ** 400
        print(f"   Resultado: {resultado}")
        print("   RESULTADO: Python representa como infinito")
    except OverflowError as e:
        print(f"   OVERFLOW ERROR capturado: {e}")
        print("   INTERRUPCION: La CPU generó interrupción de overflow")
    
    # Forzar overflow más extremo
    try:
        print("\n   Calculando número extremadamente grande...")
        base = sys.float_info.max
        resultado = base * 2.0
        print(f"   Resultado: {resultado}")
        if resultado == float('inf'):
            print("   OVERFLOW: Resultado = infinito (overflow manejado)")
    except OverflowError as e:
        print(f"   OVERFLOW ERROR: {e}")

def demostrar_underflow_float():
    """Demuestra underflow en números de punto flotante"""
    print("\n5. UNDERFLOW EN NÚMEROS FLOTANTES:")
    
    try:
        print("   Calculando número extremadamente pequeño...")
        resultado = 10.0 ** -400
        print(f"   10^-400 = {resultado}")
        
        if resultado == 0.0:
            print("   UNDERFLOW: resultado redondeado a cero")
        
        # Intentar número aún más pequeño
        resultado_extremo = sys.float_info.min / 2.0
        print(f"   Float mínimo / 2 = {resultado_extremo}")
        
    except OverflowError as e:
        print(f"   Underflow error: {e}")

def casos_practicos():
    """Demuestra casos donde el overflow es problemático"""
    print("\n6. CASOS PRÁCTICOS PROBLEMÁTICOS:")
    
    casos_problematicos = [
        ("Cálculo factorial", "factorial(100)", lambda: calcular_factorial(100)),
        ("Progresión geométrica", "2^n donde n es grande", lambda: 2 ** 1000),
        ("Cálculo compuesto", "interés compuesto extremo", lambda: calcular_interes_compuesto())
    ]
    
    for nombre, descripcion, calculo in casos_problematicos:
        print(f"\n   CASO: {nombre}:")
        print(f"      Operación: {descripcion}")
        
        try:
            resultado = calculo()
            if isinstance(resultado, int) and resultado > 10**20:
                print(f"      Resultado: Número de {len(str(resultado))} dígitos")
                print("      OBSERVACION: Python lo maneja, pero otros lenguajes fallarían")
            else:
                print(f"      Resultado: {resultado}")
        except OverflowError as e:
            print(f"      OVERFLOW detectado: {e}")
            print("      PROBLEMA: En sistemas reales esto causaría fallas")

def calcular_factorial(n):
    """Calcula factorial para demostrar crecimiento exponencial"""
    if n <= 1:
        return 1
    return n * calcular_factorial(n - 1)

def calcular_interes_compuesto():
    """Simula cálculo de interés que puede causar overflow"""
    capital = 1000
    tasa = 0.15  # 15%
    tiempo = 200  # 200 años
    
    resultado = capital * ((1 + tasa) ** tiempo)
    return resultado

def mostrar_flujo_interrupcion():
    """Explica el flujo de manejo de overflow"""
    print("\n7. FLUJO DE INTERRUPCIÓN POR OVERFLOW:")
    print("   Paso 1: ALU ejecuta operación aritmética")
    print("   Paso 2: Resultado excede bits disponibles")
    print("   Paso 3: CPU detecta overflow en flags")
    print("   Paso 4: CPU genera interrupción #4 (Overflow)")
    print("   Paso 5: SO consulta vector de interrupciones")
    print("   Paso 6: Ejecuta rutina de manejo:")
    print("           → Python: Manejo automático/infinito")
    print("           → C/C++: Comportamiento indefinido")
    print("           → Java: Wraparound silencioso")

if __name__ == "__main__":
    explicar_concepto()
    mostrar_limites_sistema()
    demostrar_comportamiento_python()
    simular_overflow_tradicional()
    demostrar_overflow_float()
    demostrar_underflow_float()
    casos_practicos()
    mostrar_flujo_interrupcion()