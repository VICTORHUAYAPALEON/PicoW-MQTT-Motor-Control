from machine import Pin, PWM
from time import sleep

in3 = Pin(13, Pin.OUT, value=0)
in4 = Pin(14, Pin.OUT, value=0)

enb = PWM(Pin(15))
enb.duty_u16(0)
enb.freq(1000)

try:
    in3.on()

    for duty in [30, 40, 50]:
        print("PWM:", duty, "%")
        enb.duty_u16(int(65535 * duty / 100))
        sleep(2)

finally:
    enb.duty_u16(0)
    in3.off()
    in4.off()
    print("Motor detenido")