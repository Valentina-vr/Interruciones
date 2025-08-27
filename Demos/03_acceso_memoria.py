"""
Demo 3: Acceso Inválido a Memoria - Violaciones de Protección
Demuestra cómo el SO maneja interrupciones por acceso a memoria no permitida
"""

import ctypes
import sys
import os

def explicar_concepto():
    """Explica el concepto de protección de memoria"""
    print("="*60)
    print("DEMO: INTERRUPCIÓN POR ACCESO INVÁLIDO A MEMORIA")
    print("="*60)
    print("Concepto: Cuando un programa intenta acceder a memoria")
    print("que no le pertenece, el MMU (Memory Management Unit)")
    print("genera una interrupción de protección de memoria.\n")

def mostrar_espacios_memoria():
    """Muestra información sobre el espacio de memoria del proceso"""
    print("1. INFORMACIÓN DEL ESPACIO DE MEMORIA:")
    proceso_id = os.getpid()
    print(f"   ID del proceso: {proceso_id}")
    
    # Obtener dirección de una variable local
    variable_local = 42
    direccion_variable = id(variable_local)
    print(f"   Dirección de variable: 0x{direccion_variable:x}")
    
    # Mostrar límites teóricos del proceso
    if sys.maxsize > 2**32:
        print("   Arquitectura: 64 bits")
        print("   Espacio virtual: 0x0000000000000000 - 0x7FFFFFFFFFFF")
    else:
        print("   Arquitectura: 32 bits")
        print("   Espacio virtual: 0x00000000 - 0x7FFFFFFF")
    
    print("   IMPORTANTE: Solo ciertas regiones son accesibles")
    print()

def demostrar_acceso_null_pointer():
    """Demuestra acceso a puntero nulo (dirección 0)"""
    print("2. ACCESO A PUNTERO NULO:")
    print("   Intentando acceder a dirección 0x0 (NULL)")
    
    try:
        # En Python esto es más difícil, pero podemos simularlo
        print("   Python protege contra esto automáticamente")
        lista_vacia = None
        print("   Accediendo a None[0]...")
        elemento = lista_vacia[0]  # Esto causará AttributeError
        
    except (AttributeError, TypeError) as e:
        print("   INTERRUPCION: Acceso a puntero nulo detectado")
        print(f"   Tipo de error: {type(e).__name__}")
        print(f"   Mensaje: {e}")
        print("   PROTECCION: Python evitó el acceso inválido")
    print()

def demostrar_acceso_memoria_crudo():
    """Demuestra acceso directo a memoria usando ctypes"""
    print("3. ACCESO DIRECTO A MEMORIA (usando ctypes):")
    print("   Intentando acceder directamente a memoria del sistema")
    
    # Intentar acceder a dirección de memoria arbitraria
    direcciones_prohibidas = [0x0, 0x1, 0xFFFFFFFF, 0x7FFFFFFF]
    
    for direccion in direcciones_prohibidas:
        print(f"\n   Intentando leer dirección: 0x{direccion:08x}")
        
        try:
            # Crear puntero a la dirección especificada
            ptr = ctypes.c_void_p(direccion)
            
            # Intentar leer desde esa dirección
            valor = ctypes.c_int.from_address(direccion)
            contenido = valor.value
            
            print(f"   INESPERADO: Contenido leído: {contenido}")
            print("   ADVERTENCIA: Esto no debería funcionar")
            
        except (OSError, ValueError, WindowsError) as e:
            print("   INTERRUPCION: Violación de protección de memoria")
            print(f"   Error del SO: {type(e).__name__}")
            print(f"   Mensaje: {e}")
            print("   RESULTADO: Acceso bloqueado por el SO")
        except Exception as e:
            print("   PROTECCION: Acceso bloqueado")
            print(f"   Error: {type(e).__name__}: {e}")

def simular_buffer_overflow():
    """Simula un buffer overflow básico"""
    print("\n4. SIMULACIÓN DE BUFFER OVERFLOW:")
    print("   En C esto causaría corrupción de memoria")
    
    # En Python las listas son dinámicas, pero podemos simular
    buffer_fijo = [0] * 10  # Buffer de 10 elementos
    print(f"   Buffer original (10 elementos): {buffer_fijo}")
    
    try:
        # Intentar escribir más allá del buffer
        print("   Intentando escribir en posición 15 (fuera del buffer)...")
        buffer_fijo[15] = 999  # Esto causará IndexError en Python
        
    except IndexError as e:
        print("   PROTECCION: Python detectó acceso fuera de límites")
        print(f"   Error: {e}")
        print("   DIFERENCIA: En C esto corrupmería memoria adyacente")
    
    # Mostrar diferencia con C usando ctypes
    print("\n   Simulando comportamiento de C con ctypes:")
    try:
        # Crear array de C
        ArrayType = ctypes.c_int * 10
        buffer_c = ArrayType()
        
        # Llenar buffer
        for i in range(10):
            buffer_c[i] = i
            
        print("   Buffer C creado correctamente")
        
        # Intentar acceso fuera de límites (peligroso)
        direccion_invalida = ctypes.addressof(buffer_c) + 1000
        ptr_invalido = ctypes.POINTER(ctypes.c_int)(direccion_invalida)
        
        # Esto podría funcionar pero es peligroso
        print("   ADVERTENCIA: Acceso fuera de límites podría funcionar")
        print("   RIESGO: Esto podría corromper memoria del sistema")
        
    except Exception as e:
        print("   PROTECCION: Sistema bloqueó acceso peligroso")
        print(f"   Error: {e}")

def demostrar_stack_overflow():
    """Demuestra stack overflow por recursión infinita"""
    print("\n5. STACK OVERFLOW POR RECURSIÓN:")
    print("   Función recursiva sin condición de parada")
    
    contador_llamadas = [0]
    limite_demo = 100  # Limitamos para la demo
    
    def recursion_infinita(n):
        contador_llamadas[0] += 1
        
        # Limitamos artificialmente para la demo
        if contador_llamadas[0] > limite_demo:
            raise RecursionError(f"Demo limitada a {limite_demo} llamadas")
            
        print(f"   Llamada recursiva #{contador_llamadas[0]}")
        return recursion_infinita(n + 1)
    
    try:
        print("   Iniciando recursión infinita...")
        recursion_infinita(1)
        
    except RecursionError as e:
        print("   INTERRUPCION: Stack overflow detectado")
        print(f"   Total de llamadas: {contador_llamadas[0]}")
        print(f"   Error: {e}")
        print("   PROTECCION: Python limitó la profundidad del stack")
        print(f"   Límite del sistema: {sys.getrecursionlimit()} llamadas")

def mostrar_flujo_proteccion():
    """Explica el flujo de protección de memoria"""
    print("\n6. FLUJO DE PROTECCIÓN DE MEMORIA:")
    print("   Paso 1: Programa intenta acceder a dirección de memoria")
    print("   Paso 2: MMU verifica permisos en tabla de páginas")
    print("   Paso 3: MMU detecta violación de acceso")
    print("   Paso 4: MMU genera interrupción de protección")
    print("   Paso 5: CPU transfiere control al SO")
    print("   Paso 6: SO consulta tabla de vectores")
    print("   Paso 7: SO ejecuta manejador de violación:")
    print("           → Registra el evento en logs")
    print("           → Envía señal SIGSEGV al proceso")
    print("           → Termina el proceso (segmentation fault)")
    print("   Paso 8: SO protege integridad del sistema")

def casos_practicos():
    """Muestra casos prácticos donde ocurren estos errores"""
    print("\n7. CASOS PRÁCTICOS COMUNES:")
    
    casos = [
        "Desreferenciar puntero no inicializado",
        "Acceder array fuera de límites", 
        "Usar memoria ya liberada (dangling pointer)",
        "Corrupción de stack por buffer overflow",
        "Acceso a memoria de otro proceso"
    ]
    
    for i, caso in enumerate(casos, 1):
        print(f"   {i}. {caso}")
        print(f"      Resultado: Segmentation fault / Access violation")
        
    print("\n   IMPORTANCIA DE LA PROTECCIÓN:")
    print("   - Evita que procesos corrompan memoria del SO")
    print("   - Previene acceso a datos de otros procesos")
    print("   - Mantiene estabilidad del sistema")
    print("   - Facilita debugging al detectar errores temprano")

if __name__ == "__main__":
    explicar_concepto()
    mostrar_espacios_memoria()
    demostrar_acceso_null_pointer()
    demostrar_acceso_memoria_crudo()
    simular_buffer_overflow()
    demostrar_stack_overflow()
    mostrar_flujo_proteccion()
    casos_practicos()