
import asyncio
from const import *
import log
import key

class Generator:

    def __init__(self, dit_time, driver):
        # time for a dit
        self.dit_time = dit_time
        # output driver
        self.driver = driver
        # state
        self.active = False


    def set_time(self, dit_time):
        self.dit_time = dit_time


    def start(self):
        self.active = True


    def stop(self):
        self.active = False


    async def run(self):
        '''return next output state and duration.'''
        while True:
            self.driver(False)
            await asyncio.sleep_ms(self, dit_time)


class Paddle(Generator):
    '''
    generator function with paddle input.
    '''

    def __init__(self, dit_time, driver, pin_dit, pin_dah, deb_time=3):
        super().__init__(dit_time, driver)
        self.key_dit = key.Key(pin_dit, deb_time)
        self.key_dah = key.Key(pin_dah, deb_time)
        # order of key presses
        self.first = space
        asyncio.create_task(self.scan())


    def set_debounce(self, deb_time):
        self.key_dit.set_debounce(deb_time)
        self.key_dah.set_debounce(deb_time)


    async def scan(self):
        '''scan paddles.'''
        while True:
            if self.key_dit.scan():
                # dit key pressed
                if self.key_dah.state == False:
                    self.first = dit
            if self.key_dah.scan():
                # dah key pressed
                if self.key_dit.state == False:
                    self.first = dah
            await asyncio.sleep_ms(1)


    async def run(self):
        # start with a short pause
        next = space

        # debugging text
        sym = {space:'space', dit:'.', dah:'-'}

        while True: # self.active:
            log.verbose(f'PD {self.key_dit.state} {self.key_dah.state} {sym[next]}')

            if next == space:
                self.driver(False)
                await asyncio.sleep_ms(self.dit_time)
            elif next == dit:
                self.driver(True)
                await asyncio.sleep_ms(self.dit_time)
                self.driver(False)
                await asyncio.sleep_ms(self.dit_time)
            elif next == dah:
                self.driver(True)
                await asyncio.sleep_ms(self.dit_time*3)
                self.driver(False)
                await asyncio.sleep_ms(self.dit_time)
            else:
                log.error('PD invalid next state')
            # get next element
            last = next
            log.info(f'PD {last}')
            if last == space:
                log.info('PD last-space')
                if self.first == dit:
                    next = dit
                elif self.first == dah:
                    next = dah
                else:
                    next = space
            elif last == dit:
                log.info('PD last-dit')
                if self.key_dah.state == True:
                    next = dah
                elif self.key_dit.state == True:
                    next = dit
                else:
                    next = space
            else:
                log.info('PD last-dah')
                if self.key_dit.state == True:
                    next = dit
                elif self.key_dah.state == True:
                    next = dah
                else:
                    next = space
            self.first = space

