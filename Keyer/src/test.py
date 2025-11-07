from time import sleep
from machine import Pin, DAC, mem32

def paddle():
    r = Pin(27, Pin.IN, Pin.PULL_UP)
    l = Pin(22, Pin.IN, Pin.PULL_UP)

    rv = None
    lv = None

    while True:
        if r.value() != rv or l.value() != lv:
            rv = r.value()
            lv = l.value()
            print(rv, lv)
        sleep(0.03)

paddle()
