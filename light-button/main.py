from machine import Pin
from time import sleep

led = Pin("LED", Pin.OUT)
blue = Pin(15, Pin.OUT)
button = Pin(14, Pin.IN, Pin.PULL_UP)

blue.on()
led.off()
sleep(0.5)
# while True:
#     now = button.value()
#     if now == 0:
#         led.on()
#         blue.on()
#     if now == 1:
#         led.off()
#         blue.off()


last = 1
while True:
    now = button.value()
    if last == 1 and now == 0:
        led.toggle()
        blue.toggle()
    last = now
    sleep(0.02)