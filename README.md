# Demostraciones de Interrupciones en Sistemas Operativos

Este proyecto contiene demostraciones prácticas de interrupciones y excepciones en sistemas operativos, implementadas en Python para fines educativos.

## Estructura del Proyecto

```
interrupciones_demo/
├── README.md
├── requirements.txt
└── demos/
    ├── 01_division_por_cero.py
    ├── 02_desbordamiento.py
    ├── 03_acceso_memoria.py
    └── 04_interrupciones_software.py
```

## Requisitos del Sistema

- Python 3.8 o superior
- Sistema operativo: Windows, Linux o macOS
- No requiere dependencias externas

## Demostraciones Incluidas

### 1. División por Cero (`01_division_por_cero.py`)

**Concepto**: Demuestra cómo el sistema operativo maneja la excepción aritmética de división por cero.

**Flujo Esperado**:
```
[Proceso ejecutándose]
    ↓
[Operación: 10 / 0]
    ↓
[CPU detecta operación inválida]
    ↓
[Genera interrupción tipo FAULT]
    ↓
[SO consulta vector de interrupciones]
    ↓
[Ejecuta rutina de manejo: ZeroDivisionError]
    ↓
[Opción 1: Termina proceso con error]
[Opción 2: Programa maneja la excepción]
```

**Resultado Visual**:
- Sin manejo: Terminación abrupta con error
- Con manejo: Captura la excepción y continúa ejecución

---

### 2. Desbordamiento Numérico (`02_desbordamiento.py`)

**Concepto**: Simula desbordamiento de enteros y manejo de números que exceden la capacidad de almacenamiento.

**Flujo Esperado**:
```
[Proceso calculando]
    ↓
[Operación: número muy grande * número muy grande]
    ↓
[Resultado excede límites de tipo de dato]
    ↓
[CPU/SO detecta overflow]
    ↓
[Genera excepción OverflowError]
    ↓
[Rutina de manejo de desbordamiento]
    ↓
[Programa decide cómo proceder]
```

**Resultado Visual**:
- Demostración de límites numéricos
- Comparación entre Python (manejo automático) vs otros lenguajes

---

### 3. Acceso Inválido a Memoria (`03_acceso_memoria.py`)

**Concepto**: Demuestra violaciones de protección de memoria y segmentation faults.

**Flujo Esperado**:
```
[Proceso intentando acceso a memoria]
    ↓
[Acceso a dirección no permitida]
    ↓
[MMU (Memory Management Unit) detecta violación]
    ↓
[Genera interrupción de protección de memoria]
    ↓
[SO consulta tabla de vectores]
    ↓
[Ejecuta manejador de segmentation fault]
    ↓
[SO termina proceso o envía señal SIGSEGV]
```

**Resultado Visual**:
- Terminación forzosa del programa
- Mensaje de error del sistema operativo
- Demostración de protección de memoria del SO

---

### 4. Interrupciones de Software (`04_interrupciones_software.py`)

**Concepto**: Simula interrupciones generadas por software usando señales del sistema operativo.

**Flujo Esperado**:
```
[Programa ejecutándose normalmente]
    ↓
[Programa solicita servicio al SO (señal)]
    ↓
[SO recibe syscall de señal]
    ↓
[SO programa interrupción de software]
    ↓
[CPU ejecuta rutina de manejo de señal]
    ↓
[Manejador personalizado procesa señal]
    ↓
[Retorna a ejecución normal]
```

**Resultado Visual**:
- Interrupción controlada de la ejecución
- Manejo personalizado de señales (SIGINT, SIGTERM)
- Continuación de ejecución tras manejo

## Diagrama General de Flujo de Interrupciones

```
                    ┌─────────────────┐
                    │   Programa      │
                    │   Ejecutándose  │
                    └─────────┬───────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │   Evento de     │
                    │   Interrupción  │
                    └─────────┬───────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ CPU Guarda      │
                    │ Estado Actual   │
                    │ (Registros, PC) │
                    └─────────┬───────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ Consulta Vector │
                    │ de Interrupciones│
                    └─────────┬───────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ Ejecuta Rutina  │
                    │ de Servicio     │
                    └─────────┬───────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ Restaura Estado │
                    │ y Continúa      │
                    └─────────────────┘
```

## Instrucciones de Uso

1. **Clonar o descargar** el proyecto
2. **Navegar** al directorio del proyecto
3. **Ejecutar cada demostración** individualmente:
   ```bash
   python demos/01_division_por_cero.py
   python demos/02_desbordamiento.py
   python demos/03_acceso_memoria.py
   python demos/04_interrupciones_software.py
   ```

## Objetivos Educativos

Al completar estas demostraciones, los estudiantes comprenderán:

- **Tipos de interrupciones**: Hardware, software y excepciones
- **Flujo de manejo**: Desde detección hasta recuperación
- **Importancia del SO**: Como mediador en el manejo de interrupciones
- **Protección del sistema**: Cómo las interrupciones protegen la estabilidad
- **Eficiencia**: Por qué las interrupciones son mejores que polling

