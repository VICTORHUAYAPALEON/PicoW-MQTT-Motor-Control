# IoT DC Motor Control — Raspberry Pi Pico W

Prototipo didáctico de control inalámbrico de un motor DC mediante **Raspberry Pi Pico W, MicroPython, L298N, WiFi, MQTT y Node-RED**.

El objetivo es integrar programación de microcontroladores, electrónica y comunicaciones IoT en una aplicación experimental reproducible para el aprendizaje de robótica.

## Demostración

[Ver video del prototipo en funcionamiento](https://youtu.be/PBBI91FHBtU)

![Prototipo experimental](docs/01_prototype.jpg)

## Arquitectura

Node-RED (interfaz de control)  
↓ MQTT  
Mosquitto (broker local, puerto 1884)  
↓ WiFi / MQTT  
Raspberry Pi Pico W (MicroPython)  
↓ PWM / GPIO  
L298N — canal B  
↓  
Motor DC

La Pico W también publica el ciclo de trabajo aplicado en el topic `motor/status`.

## Diagrama de conexiones

![Diagrama de conexiones](docs/02_wiring_diagram.PNG)

| Pico W | Pin físico | L298N |
|---|---:|---|
| GP13 | 17 | IN3 |
| GND | 18 | GND común |
| GP14 | 19 | IN4 |
| GP15 | 20 | ENB (PWM) |

El motor se conecta a OUT3 y OUT4. La Pico W se alimenta por USB y el driver mediante una fuente externa de 12 V. Se retira el jumper ENB para aplicar PWM y se comparte GND entre ambos dispositivos. El encoder no se utiliza en esta versión.

## Programación en MicroPython

- `01_motor_pwm_test.py`: prueba local del motor con ciclos de trabajo de 30 %, 40 % y 50 %.
- `02_motor_mqtt.py`: conexión WiFi, suscripción MQTT, control PWM a 1 kHz y publicación del estado aplicado.

![Ejecución en Thonny](docs/03_micropython_execution.PNG)

## Control desde Node-RED

| Topic | Función |
|---|---|
| `motor/speed` | Comandos de PWM: 0, 30, 40 y 50 |
| `motor/status` | Ciclo de trabajo aplicado |

![Flujo Node-RED y mensajes MQTT](docs/04_node_red_control.PNG)

## Puesta en marcha

1. Instalar MicroPython para Pico W y Thonny; realizar el cableado con la fuente apagada.
2. Ejecutar la prueba local del motor y verificar su funcionamiento.
3. Iniciar Mosquitto en el puerto 1884. Para esta demostración se usó una red privada con acceso anónimo (`listener 1884`, `allow_anonymous true`). No exponer el broker a Internet.
4. Configurar SSID, contraseña e IP local del broker en una copia de `02_motor_mqtt.py` que no se publique. La Pico W instala `umqtt.simple` si hace falta y dispone de acceso a Internet.
5. Iniciar Node-RED, importar `node_red_flow.json`, configurar el broker local en `localhost:1884` y desplegar el flujo.
6. Ejecutar el programa MQTT desde Thonny, verificar la conexión y probar los comandos con el motor sujeto.

## Resultados y alcance

Se validó experimentalmente el control local y remoto del motor, la recepción de comandos MQTT y la publicación del estado PWM. El programa incluye una orden STOP y una parada por ausencia de comandos durante ocho segundos en condiciones normales de ejecución.

El control se realiza en lazo abierto: se informa el PWM aplicado, no se mide la velocidad real en RPM. Es una demostración educativa, no un sistema de seguridad industrial.

## Tecnologías

Raspberry Pi Pico W · MicroPython · Thonny · L298N · PWM · WiFi · MQTT · Mosquitto · Node-RED

## Estructura

```text
01_motor_pwm_test.py
02_motor_mqtt.py
node_red_flow.json
docs/
    01_prototype.jpg
    02_wiring_diagram.PNG
    03_micropython_execution.PNG
    04_node_red_control.PNG
README.md
```

**Autor:** Víctor Javier Huayapa León — Ingeniería Mecatrónica, PUCP.
