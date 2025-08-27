#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demo 1: División por Cero - Excepción Aritmética
Demuestra cómo el SO maneja interrupciones por operaciones aritméticas inválidas
"""

def explicar_concepto():
    """Explica el concepto antes de la demostración"""
    print("="*60)
    print("DEMO: INTERRUPCIÓN POR DIVISIÓN POR CERO")
    print("="*60)
    print("Concepto: Cuando la CPU detecta una división por cero,")
    print("genera una interrupción tipo FAULT que transfiere")
    print("control al sistema operativo.\n")

def demostrar_comportamiento_real():
    """Simula lo que pasaría sin try/except pero de forma controlada"""
    print("1. COMPORTAMIENTO SIN MANEJO (simulado):")
    print("   Código: resultado = 10 / 0")
    print("   ¿Qué haría el SO normalmente?")
    
    try:
        resultado = 10 / 0
    except ZeroDivisionError as e:
        print("    INTERRUPCIÓN GENERADA")
        print(f"    Tipo: {type(e).__name__}")
        print(f"    Mensaje del SO: '{e}'")
        print("    SIN try/except → EL PROGRAMA TERMINARÍA AQUÍ")
        print("    Ningún código posterior se ejecutaría")
        print()

def demostrar_manejo_controlado():
    """Demuestra cómo manejar la excepción correctamente"""
    print("2. COMPORTAMIENTO CON MANEJO:")
    print("   Código: try/except captura la interrupción")
    
    try:
        print("   → Ejecutando: 10 / 0")
        resultado = 10 / 0
        print(f"   → Resultado: {resultado}")  # No se ejecuta
    except ZeroDivisionError as e:
        print("    INTERRUPCIÓN CAPTURADA EXITOSAMENTE")
        print(f"   Tipo: {type(e).__name__}")
        print(f"    Mensaje: '{e}'")
        print("    El programa CONTINÚA ejecutándose...")
        print("    Podemos tomar acciones correctivas")
        return "División manejada correctamente"

def mostrar_flujo_detallado():
    """Explica paso a paso lo que sucede internamente"""
    print("\n3. FLUJO INTERNO DE LA INTERRUPCIÓN:")
    print("   Paso 1: CPU ejecuta instrucción DIV")
    print("   Paso 2: ALU detecta divisor = 0")
    print("   Paso 3: CPU genera excepción #0 (Divide Error)")
    print("   Paso 4: SO guarda contexto del proceso")
    print("   Paso 5: SO consulta tabla de vectores de interrupción")
    print("   Paso 6: SO ejecuta rutina de manejo")
    print("   Paso 7: Rutina decide el destino del proceso")
    print("           → Sin try/except: TERMINAR proceso")
    print("           → Con try/except: CONTINUAR ejecución")

def casos_practicos_manejados():
    """Demuestra casos reales donde se debe manejar división por cero"""
    print("\n4. CASOS PRÁCTICOS CON MANEJO:")
    
    casos = [
        ("Cálculo de promedio", lambda: 100 / 0),
        ("Porcentaje de progreso", lambda: 50 / 0 * 100),
        ("Velocidad promedio", lambda: 200 / 0)  # distancia/tiempo
    ]
    
    for nombre, operacion in casos:
        print(f"\n   {nombre}:")
        try:
            resultado = operacion()
            print(f"      Resultado: {resultado}")
        except ZeroDivisionError:
            print("      División por cero detectada")
            print("      Acción correctiva: Usar valor por defecto")
            print("      Aplicación continúa funcionando")

def demostrar_version_sin_manejo():
    """Esta función mostraría el comportamiento real (terminación)"""
    print("\n" + "="*60)
    print("DEMOSTRACIÓN FINAL:")
    print("¿Quieres ver la terminación REAL del programa?")
    print("(El programa se cerrará abruptamente)")
    respuesta = input("Escribe 'si' para ver la terminación real: ")
    
    if respuesta.lower() == 'si':
        print("\n⚠️  EJECUTANDO SIN MANEJO - EL PROGRAMA TERMINARÁ:")
        # Esta línea causará terminación real
        resultado = 10 / 0
        print("Esta línea nunca se ejecutará")

if __name__ == "__main__":
    explicar_concepto()
    
    # Demostración controlada (sin terminar programa)
    demostrar_comportamiento_real()
    demostrar_manejo_controlado()
    mostrar_flujo_detallado()
    casos_practicos_manejados()
    
    # Opción de ver comportamiento real
    demostrar_version_sin_manejo()