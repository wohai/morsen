
import time
import asyncio
import key
import paddle

KEY_DIT = 22
KEY_DAH = 27

driver_time = time.ticks_ms()

def test_driver(state):
    '''debug output driver.'''
    global driver_time
    now = time.ticks_ms()
    diff = time.ticks_diff(now, driver_time)
    print(f'{state} {diff}ms')
    driver_time = now


def test_key():
    key_dit = key.Key(KEY_DIT, deb_time=3)

    while True:
        delta = key_dit.scan()
        print(delta, key_dit.state, key_dit.deb_count)
        if delta:
            print('DIT', state) #, state, key_dit.deb_count)


def test_paddle():
    p = paddle.Paddle(200, test_driver, 22, 27)
    try:
        asyncio.run(p.run())
    except KeyboardInterrupt:
        print('Interrupted')
    except:
        raise
    finally:
        asyncio.new_event_loop()
