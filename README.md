# ⏰ Gestor de Alarmas - Lista Circular Doble

Aplicación de escritorio que implementa una **lista doblemente circular** para gestionar alarmas con interfaz gráfica moderna.

## 🚀 Características

- ✅ **Lista Doblemente Circular**: Estructura de datos eficiente
- 🕐 **Reloj Analógico**: 5 estilos visuales con ajuste manual
- 📋 **Gestión Completa**: Agregar, eliminar, buscar, invertir alarmas
- 🎨 **Interfaz Moderna**: Diseño profesional con tema elegante
- 🔄 **Navegación Circular**: Recorre alarmas en ambas direcciones

## � Requisitos

- Python 3.10 o superior
- Tkinter (incluido en Python estándar)

## 🎮 Uso Rápido

```bash
python run.py
```

## 📖 Funcionalidades

### Control de Alarmas

- **Agregar al Inicio/Final**: Inserta alarmas en los extremos
- **Insertar Antes/Después**: Inserta relativo a una alarma existente
- **Buscar**: Encuentra y navega a una alarma específica
- **Eliminar**: Por posición (primera/última) o por valor
- **Invertir Orden**: Invierte toda la lista manteniendo el nodo actual
- **Limpiar Todo**: Elimina todas las alarmas

### Reloj Analógico

- **Ajuste Manual**: Clic en corona ⚙️ para activar
- **Arrastrar Manecillas**: Exterior=minutos, Interior=horas
- **5 Estilos**: Clásico, Moderno, Oscuro, Elegante, Minimalista
- **Navegación**: Botones ◀▶ para moverse entre alarmas

### Formato de Hora

- **Formato**: HH:MM con ceros (ejemplo: 02:30, 09:15)
- **Rango**: 01:00 a 12:59 (formato 12 horas)
- **Validación**: No permite duplicados ni formatos inválidos

## 🏗️ Estructura del Proyecto

```
doubly-circular-list-clock/
├── src/
│   ├── core/
│   │   ├── doubly_circular_list.py  # Estructura de datos
│   │   └── list_controller.py       # Lógica de negocio
│   ├── ui/
│   │   ├── main_window.py           # Ventana principal
│   │   ├── control_panel.py         # Panel de controles
│   │   ├── list_panel.py            # Panel de lista
│   │   ├── clock_panel.py           # Panel de reloj
│   │   ├── clock_widget.py          # Widget de reloj
│   │   ├── components.py            # Componentes reutilizables
│   │   └── theme.py                 # Temas y estilos
│   └── main.py
├── tests/
│   └── test_doubly_circular_list.py
├── run.py
└── README.md
```

## 🧪 Tests

```bash
python -m unittest discover tests -v
```

## 🎨 Capturas

La aplicación presenta:

- **Panel Izquierdo**: Controles de alarmas
- **Panel Central**: Lista de alarmas y recorrido circular
- **Panel Derecho**: Reloj analógico con estadísticas

## 📝 Notas Técnicas

- **Patrón de Diseño**: Composición modular
- **Type Hints**: Código completamente tipado
- **Validación**: Entrada de datos robusta
- **Optimización**: Código limpio y eficiente

## 👨‍� Desarrollo

El proyecto está optimizado para:

- Código limpio y mantenible
- Arquitectura modular
- Fácil extensión de funcionalidades
- Tests unitarios completos

## 📄 Licencia

Proyecto educativo - Estructura de Datos

---

**Desarrollado con Python + Tkinter** 🐍✨
