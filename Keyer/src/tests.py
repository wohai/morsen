
import time
import asyncio
import key
import paddle
import audio
from const import *
import log

driver_time = time.ticks_ms()

def test_driver(state):
    '''debug output driver.'''
    global driver_time
    now = time.ticks_ms()
    diff = time.ticks_diff(now, driver_time)
    print(f'{state} {diff}ms')
    driver_time = now


def test_key():
    key_dit = key.Key(PIN_DIT, deb_time=3)

    while True:
        delta = key_dit.scan()
        print(delta, key_dit.state, key_dit.deb_count)
        if delta:
            print('DIT', state) #, state, key_dit.deb_count)


def test_paddle():
    log.enable('PD', 'EIV')
    a = audio.SineGen(pin_dac=PIN_AUDIO, pin_led=PIN_RED, frequency=800)
    p = paddle.Paddle(100, a.enable, PIN_DIT, PIN_DAH)
    try:
        asyncio.run(p.run())
    except KeyboardInterrupt:
        print('Interrupted')
    except:
        raise
    finally:
        asyncio.new_event_loop()
