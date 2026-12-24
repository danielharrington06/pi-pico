from machine import Pin
from time import sleep

led = Pin("LED", Pin.OUT)
blue = Pin(15, Pin.OUT)

blue.on()
led.off()
sleep(0.5)
while True:
    led.toggle()
    blue.toggle()
    sleep(0.5)