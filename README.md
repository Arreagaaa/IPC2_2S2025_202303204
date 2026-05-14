# Introducción a la Programación y Computación 2 (IPC2)

**Carnet:** 202303204  
**Curso:** Introducción a la Programación y Computación 2 - 2S2025  
**Universidad:** Universidad de San Carlos de Guatemala

---

## 📋 Descripción General

Este repositorio contiene todas las prácticas y proyectos desarrollados durante el curso de **Introducción a la Programación y Computación 2 (IPC2)**. El curso enfatiza la aplicación de **Estructuras de Datos Abstractas (TDAs)**, algoritmos, programación orientada a objetos, y desarrollo de aplicaciones con interfaces gráficas y web.

## 🎯 Competencias Desarrolladas

- ✅ **Estructuras de Datos Dinámicas:** Implementación de Colas (FIFO), Pilas (LIFO) y Listas Enlazadas desde cero
- ✅ **Programación Orientada a Objetos:** Diseño y uso de clases, herencia y polimorfismo en Python
- ✅ **Algoritmos Avanzados:** Clustering, búsqueda y optimización
- ✅ **Desarrollo de Interfaces Gráficas:** Tkinter para aplicaciones desktop
- ✅ **Desarrollo Web:** Flask y Django con arquitectura microservicios
- ✅ **Procesamiento de Datos:** Parseo XML, generación de reportes HTML y visualización con Graphviz
- ✅ **Arquitectura de Software:** Separación de responsabilidades (MVC, modelos, controladores, servicios)

---

## 📁 Estructura del Repositorio

```
IPC2_2S2025_202303204/
├── Practica1/                    # Práctica: Sistema de Gestión de Biblioteca
├── Practica2/                    # Práctica: Sistema de Gestión de Turnos Médicos
├── Proyecto1/                    # Proyecto: AgriPrecision AI
├── Proyecto2/                    # Proyecto: GuateRiegos 2.0
├── Proyecto3/                    # Proyecto: Sistema de Facturación en la Nube
├── .gitignore                    # Configuración Git
└── README.md                     # Este archivo
```

---

## 🏫 Prácticas

### 📚 Práctica 1: Sistema de Gestión de Biblioteca Digital

**Ubicación:** [`./Practica1/`](Practica1/)

#### 📖 Descripción
Sistema para gestionar una biblioteca que administra tanto libros físicos como digitales. Implementa conceptos básicos de OOP con clases para diferentes tipos de materiales.

#### 🎯 Objetivos
- Aplicar herencia y polimorfismo en Python
- Diseñar una jerarquía de clases coherente
- Implementar métodos de búsqueda y gestión de inventario

#### 🛠️ Tecnologías
- **Python 3.x**
- **Programación Orientada a Objetos**
- **Estructuras de datos básicas**

#### 📊 Estructura
```
Practica1/
├── src/
│   ├── main.py                 # Punto de entrada
│   ├── clases/
│   │   ├── material_biblioteca.py   # Clase base
│   │   ├── libro_fisico.py         # Implementación: libros físicos
│   │   └── libro_digital.py        # Implementación: libros digitales
│   └── utils/
│       └── menu.py             # Interfaz de menú
└── README.md                   # Documentación específica
```

#### ▶️ Cómo Ejecutar
```bash
cd Practica1
python3 src/main.py
```

---

### 🏥 Práctica 2: Sistema de Gestión de Turnos Médicos

**Ubicación:** [`./Practica2/`](Practica2/)

#### 📖 Descripción
Sistema digitalizado para gestionar turnos en una clínica médica implementando una cola FIFO. Incluye interfaz gráfica moderna con Tkinter y visualización con Graphviz.

#### 🎯 Objetivos
- Implementar colas (FIFO) como estructura de datos fundamental
- Desarrollar interfaces gráficas interactivas con Tkinter
- Visualizar estructuras de datos con Graphviz
- Aplicar TDAs en problemas del mundo real

#### ✨ Características Principales
- 📝 **Registro de pacientes** con nombre, edad y especialidad
- 👀 **Visualización en tiempo real** de la cola de turnos
- 👨‍⚕️ **Atención de pacientes** siguiendo orden FIFO
- ⏱️ **Cálculo automático** de tiempos de espera
- 🔍 **Búsqueda de pacientes** en la cola
- 📊 **Estadísticas** por especialidad médica
- 🎨 **Visualización gráfica** con Graphviz

#### 🛠️ Tecnologías
- **Python 3.x**
- **Tkinter** - Interfaz gráfica
- **Graphviz** - Visualización de datos
- **TDA: Cola FIFO** - Gestión de turnos

#### 📊 Estructura
```
Practica2/
├── src/
│   ├── main.py                 # Punto de entrada
│   ├── controllers/
│   │   └── turnos.py          # Lógica de turnos
│   ├── models/
│   │   ├── cola.py            # Implementación TDA Cola
│   │   ├── nodo.py            # Nodo para estructura enlazada
│   │   └── paciente.py        # Modelo de paciente
│   ├── utils/
│   │   └── graphviz_generator.py  # Generación de visualización
│   └── views/
│       └── main_page.py       # Interfaz Tkinter
├── Docs/
├── requirements.txt           # Dependencias
└── README.md
```

#### ▶️ Cómo Ejecutar
```bash
cd Practica2
pip install -r requirements.txt
python3 src/main.py
```

---

## 🚀 Proyectos

### 🌾 Proyecto 1: AgriPrecision AI - Optimización de Estaciones Base Agrícolas

**Ubicación:** [`./Proyecto1/`](Proyecto1/)

#### 📖 Descripción
Sistema computacional avanzado que utiliza algoritmos de clustering para optimizar la distribución de estaciones base de sensores en campos agrícolas. Reduce costos de infraestructura hasta un **40%** manteniendo eficiencia de monitoreo.

#### 🌟 Características Destacadas
- 🧠 **Algoritmo de Clustering Inteligente** - Fase 3 para optimización
- 💰 **Reducción de Costos** - Hasta 40% menos infraestructura
- 🔄 **Procesamiento Eficiente** - Maneja datos agrícolas a gran escala
- 📊 **Visualización Interactiva** - Matrices con Graphviz
- 🎮 **Interfaz Intuitiva** - Menú numerado

#### 🎯 Objetivos
- Implementar algoritmos complejos de clustering
- Optimizar estructuras de datos para mejor rendimiento
- Procesar archivos XML de configuración
- Visualizar resultados con matrices gráficas

#### 🛠️ Tecnologías
- **Python 3.11+**
- **Algoritmos de Clustering**
- **Procesamiento XML**
- **Graphviz** - Visualización
- **Estructuras de datos optimizadas**

#### 📊 Estructura
```
Proyecto1/
├── src/
│   ├── data/
│   │   ├── archivo_entrada_*.xml    # Archivos de entrada de ejemplo
│   │   └── camposAgricolas.xml      # Datos de campos agrícolas
│   ├── logic/
│   │   └── sistema_agricultura.py   # Lógica principal de optimización
│   ├── models/
│   │   ├── campo.py                 # Modelo de campo agrícola
│   │   ├── estacion.py              # Modelo de estación base
│   │   ├── sensor.py                # Modelo de sensor
│   │   ├── matriz.py                # TDA: Matriz
│   │   ├── lista_enlazada.py        # TDA: Lista enlazada
│   │   ├── nodo.py                  # Nodo para estructuras
│   │   ├── frecuencia.py            # Frecuencia de sensores
│   │   └── par_clave_valor.py       # TDA: Par clave-valor
│   └── utils/
│       └── menu.py                  # Interfaz de menú
├── main.py                          # Punto de entrada
├── run_proyecto_completo.py         # Script de ejecución completa
└── README.md
```

#### ▶️ Cómo Ejecutar
```bash
cd Proyecto1
python3 main.py
# O para ejecución completa:
python3 run_proyecto_completo.py
```

---

### 🌾 Proyecto 2: GuateRiegos 2.0 - Sistema de Riego Robótico Automatizado

**Ubicación:** [`./Proyecto2/`](Proyecto2/)

#### 📖 Descripción
Sistema completo de simulación de riego robótico desarrollado en Python con interfaz web Flask. Implementa exclusivamente TDAs personalizados (sin usar librerías estándar) y cumple especificaciones Release 3.

#### 🚀 Funcionalidades Principales
- ✅ **Parseo XML** - Lectura y validación de archivos de configuración
- ✅ **Simulación Realista** - Ejecución de planes de riego con restricciones temporales
- ✅ **TDAs Personalizados** - Lista enlazada, Cola FIFO, Pila LIFO (implementados desde cero)
- ✅ **Generación XML** - Salida con estadísticas e instrucciones
- ✅ **Reportes HTML** - Informes detallados con CSS embebido
- ✅ **Grafos Graphviz** - Visualización de TDAs en tiempo real

#### 🌐 Interfaz Web (Flask)
- 🏠 **Landing Page** - Estado del sistema y navegación
- 📤 **Carga de Archivos** - Upload con validación
- 🎮 **Simulación Interactiva** - Control y visualización
- 📊 **Reportes Web** - Generación y descarga de informes
- 📈 **Gráficos TDA** - Visualización interactiva por tiempo
- ❓ **Ayuda** - Guías de uso e información

#### 🎨 Diseño UI/UX
- Bootstrap 5 - Framework CSS moderno y responsivo
- Font Awesome - Iconografía profesional
- Tema Verde Agrícola - Colores contextualizados
- Animaciones CSS - Transiciones suaves

#### 🛠️ Tecnologías
- **Python 3.13**
- **Flask** - Framework web
- **Jinja2** - Motor de templates
- **Bootstrap 5 + Font Awesome**
- **Graphviz** - Generación de gráficos
- **XML** - Procesamiento de datos

#### 📊 Estructura
```
Proyecto2/
├── app/
│   ├── __init__.py
│   ├── controllers/
│   │   └── sistema_riego.py     # Lógica de riego
│   ├── models/
│   │   ├── dron.py              # Modelo de dron
│   │   ├── hilera.py            # Hilera de plantas
│   │   ├── invernadero.py       # Invernadero
│   │   ├── plan_riego.py        # Plan de riego
│   │   ├── planta.py            # Modelo de planta
│   │   ├── resultado.py         # Resultado de simulación
│   │   └── simulacion.py        # Simulador
│   ├── tdas/                    # TDAs PERSONALIZADOS
│   │   ├── cola.py              # Cola FIFO
│   │   ├── lista_enlazada.py    # Lista enlazada
│   │   ├── pila.py              # Pila LIFO
│   │   └── nodo.py              # Nodo base
│   ├── utils/
│   │   ├── graphviz_generator.py
│   │   ├── html_generator.py
│   │   ├── xml_generator.py
│   │   └── xml_parser.py
│   └── views/                   # Templates HTML (Jinja2)
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── simulation.html
│   ├── visualization.html
│   └── ...
├── input/
│   └── entrada.xml              # Archivo de entrada de ejemplo
├── app.py                       # Aplicación Flask
├── requirements.txt
└── README.md
```

#### ▶️ Cómo Ejecutar
```bash
cd Proyecto2
pip install -r requirements.txt
python3 app.py
# Acceder a: http://localhost:5000
```

---

### ☁️ Proyecto 3: Sistema de Facturación de Infraestructura en la Nube

**Ubicación:** [`./Proyecto3/`](Proyecto3/)

#### 📖 Descripción
Sistema de facturación para Tecnologías Chapinas S.A. que gestiona servicios de infraestructura en la nube (recursos, categorías, configuraciones, clientes, instancias y consumos). Implementa arquitectura de **microservicios** con separación frontend-backend.

#### 🏗️ Arquitectura
El proyecto implementa dos componentes principales:
- **Backend:** API REST Flask para procesamiento y almacenamiento
- **Frontend:** Aplicación web Django para interfaz de usuario

#### ✨ Características Principales
- 👥 **Gestión de Clientes** - Registro y administración
- 💾 **Recursos Infraestructura** - HARDWARE y SOFTWARE
- 📦 **Configuraciones** - Combos de recursos predefinidos
- ☁️ **Instancias** - Despliegue de servicios en la nube
- 📊 **Consumos y Facturación** - Cálculo automático de facturas
- 🔍 **Validaciones** - NIT, fechas, integridad de datos
- 📄 **Reportes** - Informes de facturación

#### 🛠️ Tecnologías

**Backend:**
- Python 3.x
- Flask 2.2.5
- REST API (HTTP/JSON)
- XML Persistente (Base de datos)

**Frontend:**
- Python 3.x
- Django 4.2.10
- Tailwind CSS (CDN)
- Templates Jinja2

#### 📊 Estructura
```
Proyecto3/
├── backend/
│   ├── app.py                      # Aplicación Flask principal
│   ├── requirements.txt
│   ├── models/
│   │   ├── domain.py              # Modelos de dominio
│   │   ├── parser.py              # Parseo de XML
│   │   ├── storage.py             # Almacenamiento XML
│   │   └── validators.py          # Validaciones
│   └── services/
│       ├── billing.py             # Servicio de facturación
│       └── reports.py             # Servicio de reportes
│
├── frontend/
│   ├── manage.py                   # Django management
│   ├── requirements.txt
│   ├── app/
│   │   ├── views.py               # Vistas Django
│   │   ├── urls.py                # Rutas
│   │   └── templates/             # Plantillas HTML
│   └── core/
│       ├── settings.py            # Configuración
│       ├── urls.py
│       └── wsgi.py
│
├── start.py                        # Script para iniciar ambos servicios
└── README.md
```

#### ▶️ Cómo Ejecutar

**Opción 1: Automático (recomendado)**
```bash
cd Proyecto3
python3 start.py
```

**Opción 2: Manual**

Terminal 1 - Backend:
```bash
cd Proyecto3/backend
pip install -r requirements.txt
python3 app.py
```

Terminal 2 - Frontend:
```bash
cd Proyecto3/frontend
pip install -r requirements.txt
python3 manage.py runserver
```

Acceder a: `http://localhost:8000`

---

## 🎓 Conceptos Clave Aprendidos

### 📚 Estructuras de Datos Abstractas (TDAs)
- **Cola (FIFO)** - First In, First Out
- **Pila (LIFO)** - Last In, First Out
- **Lista Enlazada** - Estructura dinámica
- **Matriz** - Estructura bidimensional
- **Árbol** - Jerarquías y búsqueda
- **Grafo** - Relaciones complejas

### 🔧 Patrones de Diseño
- **MVC** - Model-View-Controller
- **Separación de responsabilidades**
- **Microservicios** - Frontend/Backend independientes
- **Factory Pattern** - Creación de objetos
- **Singleton** - Instancia única

### 🌐 Desarrollo Web
- **REST API** - Arquitectura de servicios web
- **XML/JSON** - Formatos de datos
- **Templates** - Jinja2, HTML dinámico
- **CRUD** - Operaciones básicas de base de datos
- **Validación de datos** - Integridad y seguridad

---

## 📚 Referencias y Tecnologías Utilizadas

### Python & OOP
- [Python 3 Documentation](https://docs.python.org/3/)
- Programación Orientada a Objetos
- Herencia y polimorfismo

### Frameworks Web
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Django Documentation](https://docs.djangoproject.com/)

### Interfaz Gráfica
- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)

### Visualización
- [Graphviz](https://graphviz.org/)

### Procesamiento de Datos
- XML con ElementTree
- JSON
- CSV

---

## 💻 Requisitos Generales

- **Python 3.10+**
- **pip** - Gestor de paquetes Python
- **Graphviz** - Para visualización de datos (opcional pero recomendado)

### Instalación de Graphviz
```bash
# Ubuntu/Debian
sudo apt-get install graphviz

# macOS
brew install graphviz

# Windows
# Descargar desde https://graphviz.org/download/
```

---

## 📝 Licencia

Este proyecto es académico y fue desarrollado como parte del curso IPC2 en la Universidad de San Carlos de Guatemala.

---

## 👤 Autor

**Christian Javier Rivas Arreaga**  
Carnet: 202303204  
Curso: IPC2 - 2S2025  
Universidad de San Carlos de Guatemala

---

## 📞 Contacto y Soporte

Para preguntas sobre el proyecto o los conceptos implementados, consulta la documentación específica en cada carpeta de práctica/proyecto.