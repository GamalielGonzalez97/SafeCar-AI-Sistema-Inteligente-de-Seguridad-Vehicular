# SafeCar AI - Sistema Inteligente de Seguridad Vehicular

> Proyecto actualmente en desarrollo.

## Descripción

SafeCar AI es un sistema de seguridad vehicular desarrollado con Python y Flask que busca prevenir accidentes ocasionados por altas temperaturas dentro de vehículos cerrados.

El sistema utiliza visión por computadora para detectar la presencia de personas mediante la cámara del dispositivo. Una vez detectado un ocupante, el sistema monitorea variables como:

- Presencia de personas dentro del vehículo.
- Temperatura interior.
- Tiempo de permanencia dentro del vehículo.

Cuando se cumplen ciertas condiciones de riesgo (por ejemplo, temperatura elevada y una persona permaneciendo dentro del vehículo durante un período prolongado), el sistema puede ejecutar acciones automáticas como:

- Envío de alertas por correo electrónico.
- Notificaciones por WhatsApp.
- Apertura automática de ventanas (simulada en esta versión de desarrollo).
- Registro de eventos para monitoreo.

## Estado del Proyecto

desarrollo activo.

Funciones implementadas:

- Detección facial mediante cámara.
- Monitoreo de presencia humana.
- Interfaz web con Flask.
- Simulación de temperatura en tiempo real.
- Registro de eventos.

Funciones en desarrollo:

- Integración completa de alertas WhatsApp.
- Integración con sensores físicos de temperatura.
- Automatización real de apertura de ventanas.
- Optimización de precisión en detección.

## Tecnologías Utilizadas

- Python
- Flask
- OpenCV
- Haar Cascade
- HTML5
- CSS3
- JavaScript
- SQLite
- Git
- GitHub

## Estructura del Proyecto

txt
SafeCarAI/
│
├── app.py
├── deteccion_rostro.py
├── templates/
├── static/
├── database/
└── requirements.txt

````

### app.py

Servidor principal desarrollado con Flask.

Responsabilidades:

* Levantar la aplicación web.
* Mostrar la información de monitoreo.
* Gestionar eventos y alertas.
* Administrar la temperatura simulada.

### deteccion_rostro.py

Módulo encargado de la visión por computadora.

Responsabilidades:

* Capturar video en tiempo real.
* Detectar rostros y presencia humana.
* Comunicar eventos al sistema principal.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/GamalielGonzalez97/SafeCar-AI-Sistema-Inteligente-de-Seguridad-Vehicular.git
````

Entrar al proyecto:

```bash
cd SafeCarAI
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

El sistema requiere ejecutar dos procesos independientes.

### Terminal 1 - Iniciar servidor Flask

```bash
python app.py
```

Esto iniciará la interfaz web y los servicios principales.

### Terminal 2 - Iniciar detección facial

```bash
python deteccion_rostro.py
```

Esto activará la cámara y comenzará la detección de personas en tiempo real.

Una vez iniciados ambos procesos, el sistema comenzará a monitorear la presencia de ocupantes y las condiciones de seguridad configuradas.

## Objetivo

Desarrollar una solución tecnológica que ayude a prevenir accidentes relacionados con personas atrapadas dentro de vehículos bajo condiciones de temperatura extrema mediante visión artificial, monitoreo ambiental y automatización de alertas.
