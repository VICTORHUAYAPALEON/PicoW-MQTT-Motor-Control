
SSID = "INGRESE_SU_RED"
PASSWORD = "INGRESE_SU_PASSWORD"
BROKER = "INGRESE_SU_IPv4"

import network
import time
from machine import Pin, PWM

# Configuración del L298N
in3 = Pin(13, Pin.OUT, value=0)
in4 = Pin(14, Pin.OUT, value=0)
enb = PWM(Pin(15))
enb.duty_u16(0)
enb.freq(1000)

# Conexión WiFi
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)

print("Conectando WiFi...")

while not wifi.isconnected():
    time.sleep(1)

print("WiFi conectado:", wifi.ifconfig()[0])

# Instalar librería MQTT si falta
try:
    from umqtt.simple import MQTTClient
except ImportError:
    import mip
    mip.install("umqtt.simple")
    from umqtt.simple import MQTTClient

# Configuración MQTT
client = MQTTClient("pico-motor", BROKER, port=1884)

CMD = b"motor/speed"
STATUS = b"motor/status"

duty = 0
last_command = time.ticks_ms()

def set_speed(value):
    global duty, last_command

    duty = value
    last_command = time.ticks_ms()

    in3.value(1 if duty > 0 else 0)
    in4.off()
    enb.duty_u16(int(65535 * duty / 100))

    print("PWM:", duty, "%")
    client.publish(STATUS, str(duty).encode())

def callback(topic, msg):
    try:
        value = int(msg)
    except ValueError:
        return

    if value in (0, 30, 40, 50):
        set_speed(value)

try:
    client.set_callback(callback)
    client.connect()
    client.subscribe(CMD)

    print("MQTT conectado. Esperando comandos...")
    set_speed(0)

    while True:
        client.check_msg()

        # Parada automática después de 8 segundos
        if duty > 0:
            if time.ticks_diff(time.ticks_ms(), last_command) > 8000:
                set_speed(0)

        time.sleep_ms(50)

finally:
    enb.duty_u16(0)
    in3.off()
    in4.off()
    print("Motor detenido")
