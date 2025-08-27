#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demo 4: Interrupciones de Software - Señales del Sistema Operativo
Demuestra cómo los programas pueden generar interrupciones de software y manejar señales
"""

import signal
import os
import sys
import time
import threading

def explicar_concepto():
    """Explica el concepto de interrupciones de software"""
    print("="*60)
    print("DEMO: INTERRUPCIONES DE SOFTWARE")
    print("="*60)
    print("Concepto: Interrupciones generadas por software mediante")
    print("llamadas al sistema (syscalls) para solicitar servicios")
    print("del SO o comunicarse entre procesos.\n")

def mostrar_senales_disponibles():
    """Muestra las señales disponibles en el sistema"""
    print("1. SEÑALES DISPONIBLES EN EL SISTEMA:")
    
    # Señales básicas disponibles en todos los sistemas
    senales_comunes = [
        (signal.SIGINT, "SIGINT", "Ctrl+C - Interrupción por teclado"),
        (signal.SIGTERM, "SIGTERM", "Terminación solicitada"),
        (signal.SIGABRT, "SIGABRT", "Abortar proceso"),
    ]
    
    # Añadir señales específicas según el SO (verificando disponibilidad)
    señales_opcionales = [
        ('SIGKILL', "Terminación forzosa (no capturable)"),
        ('SIGUSR1', "Señal definida por usuario 1"),
        ('SIGUSR2', "Señal definida por usuario 2"),
        ('SIGALRM', "Alarma de timer"),
        ('SIGHUP', "Hang up - desconexión de terminal"),
        ('SIGPIPE', "Tubería rota")
    ]
    
    for nombre_señal, descripcion in señales_opcionales:
        if hasattr(signal, nombre_señal):
            numero = getattr(signal, nombre_señal)
            senales_comunes.append((numero, nombre_señal, descripcion))
    
    print(f"   Proceso actual (PID): {os.getpid()}")
    print(f"   Sistema operativo: {os.name}")
    print("   Señales disponibles:")
    
    for numero, nombre, descripcion in senales_comunes:
        print(f"   {numero:2d} - {nombre:8s}: {descripcion}")
    
    print()

def manejar_sigint(numero_señal, frame):
    """Manejador personalizado para SIGINT (Ctrl+C)"""
    print("\n   INTERRUPCION CAPTURADA!")
    print(f"   Señal recibida: {numero_señal} (SIGINT)")
    print(f"   Frame de ejecución: {frame.f_code.co_filename}:{frame.f_lineno}")
    print("   DECISION: Ignorar Ctrl+C y continuar")
    print("   (Presiona Ctrl+C nuevamente si quieres salir)\n")
    
    # Contador de interrupciones
    if not hasattr(manejar_sigint, 'contador'):
        manejar_sigint.contador = 0
    manejar_sigint.contador += 1
    
    if manejar_sigint.contador >= 2:
        print("   Segunda interrupción detectada - Terminando programa...")
        sys.exit(0)

def demostrar_manejo_sigint():
    """Demuestra el manejo de SIGINT (Ctrl+C)"""
    print("2. MANEJO DE SIGINT (Ctrl+C):")
    print("   Configurando manejador personalizado para Ctrl+C")
    
    # Instalar manejador personalizado
    señal_anterior = signal.signal(signal.SIGINT, manejar_sigint)
    
    print("   INSTRUCCIONES:")
    print("   - El programa ignorará el primer Ctrl+C")
    print("   - Presiona Ctrl+C para generar interrupción")
    print("   - Presiona Ctrl+C dos veces para salir")
    print("   - O espera 10 segundos para continuar automáticamente")
    
    inicio = time.time()
    contador = 0
    
    try:
        while time.time() - inicio < 10:
            print(f"   Ejecutando... ({contador + 1}/10 segundos)")
            time.sleep(1)
            contador += 1
            
        print("   Tiempo agotado - Continuando con siguiente demo")
        
    except KeyboardInterrupt:
        print("   Interrupción no manejada (esto no debería pasar)")
    finally:
        # Restaurar manejador original
        signal.signal(signal.SIGINT, señal_anterior)
        print("   Manejador original de SIGINT restaurado")

def generar_señal_personalizada():
    """Genera y maneja una señal personalizada"""
    print("\n3. SEÑAL PERSONALIZADA (SIGUSR1):")
    
    if not hasattr(signal, 'SIGUSR1'):
        print("   SIGUSR1 no disponible en este sistema (Windows)")
        return
    
    def manejar_sigusr1(numero_señal, frame):
        print("   SEÑAL PERSONALIZADA RECIBIDA!")
        print(f"   Señal: {numero_señal} (SIGUSR1)")
        print("   Mensaje: Operación personalizada ejecutada")
        print("   Estado: Procesamiento completado")
    
    # Instalar manejador
    signal.signal(signal.SIGUSR1, manejar_sigusr1)
    
    print("   Enviando SIGUSR1 al proceso actual...")
    proceso_id = os.getpid()
    
    try:
        # Enviar señal a nosotros mismos
        os.kill(proceso_id, signal.SIGUSR1)
        time.sleep(0.1)  # Dar tiempo para procesar
        print("   Señal enviada y procesada exitosamente")
        
    except OSError as e:
        print(f"   Error enviando señal: {e}")

def demostrar_timer_con_alarma():
    """Demuestra uso de alarma como interrupción temporal"""
    print("\n4. INTERRUPCIÓN POR TIMER (SIGALRM):")
    
    if not hasattr(signal, 'SIGALRM'):
        print("   SIGALRM no disponible en este sistema (Windows)")
        print("   Simulando con threading.Timer...")
        
        def simular_alarma():
            print("   TIMER EXPIRADO!")
            print("   Interrupción simulada por timer")
            print("   Acción: Ejecutar tarea programada")
        
        timer = threading.Timer(3.0, simular_alarma)
        timer.start()
        
        print("   Timer programado para 3 segundos...")
        print("   Trabajando mientras tanto...")
        
        for i in range(5):
            print(f"   Trabajo... {i+1}/5")
            time.sleep(1)
        
        timer.join()
        return
    
    def manejar_alarma(numero_señal, frame):
        print("   ALARMA ACTIVADA!")
        print(f"   Señal: {numero_señal} (SIGALRM)")
        print("   Tiempo límite alcanzado")
        print("   Ejecutando rutina de emergencia...")
    
    # Instalar manejador de alarma
    signal.signal(signal.SIGALRM, manejar_alarma)
    
    print("   Programando alarma para 3 segundos...")
    signal.alarm(3)
    
    # Simular trabajo que puede ser interrumpido
    try:
        for i in range(5):
            print(f"   Procesando tarea {i+1}/5...")
            time.sleep(1)
            
    except Exception as e:
        print(f"   Proceso interrumpido: {e}")
    
    # Cancelar alarma si queda tiempo
    signal.alarm(0)

def demostrar_comunicacion_entre_procesos():
    """Demuestra comunicación básica entre procesos usando señales"""
    print("\n5. COMUNICACIÓN ENTRE PROCESOS:")
    
    proceso_actual = os.getpid()
    print(f"   Proceso principal (PID): {proceso_actual}")
    
    if os.name == 'posix':  # Unix/Linux/Mac
        print("   Creando proceso hijo para demostración...")
        
        def manejar_señal_hijo(numero_señal, frame):
            print(f"   [HIJO] Señal {numero_señal} recibida del padre")
            print("   [HIJO] Procesando solicitud...")
            print("   [HIJO] Enviando confirmación de vuelta...")
        
        pid_hijo = os.fork()
        
        if pid_hijo == 0:  # Proceso hijo
            signal.signal(signal.SIGUSR1, manejar_señal_hijo)
            print("   [HIJO] Proceso hijo iniciado, esperando señales...")
            time.sleep(5)  # Esperar señales
            sys.exit(0)
        else:  # Proceso padre
            time.sleep(1)  # Dar tiempo al hijo para configurarse
            print("   [PADRE] Enviando señal al proceso hijo...")
            os.kill(pid_hijo, signal.SIGUSR1)
            
            # Esperar al proceso hijo
            os.waitpid(pid_hijo, 0)
            print("   [PADRE] Comunicación completada")
    else:
        print("   Comunicación entre procesos con fork() no disponible en Windows")
        print("   En sistemas Unix/Linux esto permitiría comunicación real")

def mostrar_flujo_interrupcion_software():
    """Explica el flujo completo de interrupciones de software"""
    print("\n6. FLUJO DE INTERRUPCIÓN DE SOFTWARE:")
    print("   Paso 1: Programa ejecuta syscall o recibe señal")
    print("   Paso 2: SO identifica el tipo de interrupción software")
    print("   Paso 3: SO consulta tabla de manejadores de señales")
    print("   Paso 4: SO guarda contexto del proceso")
    print("   Paso 5: SO ejecuta manejador correspondiente")
    print("   Paso 6: Manejador procesa la señal/solicitud")
    print("   Paso 7: SO restaura contexto del proceso")
    print("   Paso 8: Proceso continúa o termina según el manejador")
    
def casos_de_uso_practicos():
    """Muestra casos prácticos de interrupciones de software"""
    print("\n7. CASOS PRÁCTICOS:")
    
    casos = [
        "Ctrl+C para terminar programa (SIGINT)",
        "Manejo limpio de cierre de aplicación (SIGTERM)",
        "Rotación de logs por señal (SIGUSR1)",
        "Recarga de configuración (SIGUSR2)",
        "Timeout de operaciones (SIGALRM)",
        "Comunicación entre procesos padre-hijo",
        "Manejo de errores de división por cero (SIGFPE)",
        "Detección de violaciones de memoria (SIGSEGV)"
    ]
    
    print("   Aplicaciones comunes de interrupciones de software:")
    for i, caso in enumerate(casos, 1):
        print(f"   {i}. {caso}")
    
    print("\n   VENTAJAS:")
    print("   - Comunicación asíncrona entre procesos")
    print("   - Manejo elegante de eventos del sistema")
    print("   - Control fino sobre el comportamiento del programa")
    print("   - Integración con herramientas del sistema operativo")

if __name__ == "__main__":
    explicar_concepto()
    mostrar_senales_disponibles()
    demostrar_manejo_sigint()
    generar_señal_personalizada()
    demostrar_timer_con_alarma()
    demostrar_comunicacion_entre_procesos()
    mostrar_flujo_interrupcion_software()
    casos_de_uso_practicos()
    
    print("\n" + "="*60)
    print("TODAS LAS DEMOSTRACIONES COMPLETADAS")
    print("="*60)