
from machine import Pin

class Key:
    '''debounced key input.'''

    def __init__(self, pin_num, deb_time):
        self.pin = Pin(pin_num, Pin.IN, Pin.PULL_UP)
        # debounce time
        self.deb_time = deb_time
        # debounce counter
        self.deb_count = 0
        # state: True = pressed, False = released
        self.state = False


    def scan(self):
        '''scan pin, return True on active edge.'''
        delta = False
        if self.pin.value() == 0:
            # key detected
            if self.deb_count < self.deb_time:
                self.deb_count += 1
                if self.deb_count == self.deb_time:
                    if self.state == False:
                        # new keystroke
                        delta = True
                        self.state = True
        else:
            # key not pressed
            if self.deb_count > 0:
                self.deb_count -= 1
                if self.deb_count == 0:
                    # key released
                    delta = True
                    self.state = False
        return delta


    def set_debounce(self, deb_time):
        self.deb_time = deb_time


