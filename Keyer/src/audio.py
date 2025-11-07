#------------------------------------------------------------------------------
# driver for DAC sine wave generator using registers
# https://www.i-programmer.info/programming/148-hardware/16391-esp32-in-micropython-using-hardware-registers.html
#------------------------------------------------------------------------------

from machine import Pin, DAC, mem32

class SineGen:
    '''control sine wave generator over registers.'''

    REG1 = 0x3FF48898 # SENS_SAR_DAC_CTRL1_REG
    REG2 = 0x3FF4889C # SENS_SAR_DAC_CTRL2_REG

    def __init__(self, pin, channel=2, frequency=1000, volume=1):
        # basic DAC init with standard function
        self.dac = DAC(Pin(pin))
        self.dac.write(128)
        # channel setting (0, 1)
        self.channel = (channel-1) & 1
        # select channel
        self.set_reg(self.REG2, 1, 24+self.channel, 1)
        # basic parameters
        self.set_frequency(frequency)
        self.set_volume(volume)
        self.set_offset(0)
        self.set_phase(2)
        # enable generator
        self.set_reg(self.REG1, 1, 16, 1)


    def set_reg(self, adr, val, bit_ofs, bit_len):
        mask = ((2**bit_len) - 1) << bit_ofs
        data = val << bit_ofs
        mem32[adr] = (mem32[adr] & ~mask) | (data & mask)
        # print(f'adr:{adr:08x} data:{data:08x} mask:{mask:08X} result:{mem32[adr]:08X}')


    def enable(self, val):
        self.set_reg(self.REG2, 1 if val else 0, 24+self.channel, 1)


    def set_frequency(self, val):
        step = int(val * 65536 / 8000000) & 0xFFFF
        self.set_reg(self.REG1, step, 0, 16)


    def set_volume(self, val):
        '''only 4 steps: 4=1/1, 3=1/2, 2=1/4, 1=1/8'''
        val = 1 if val < 1 else 4 if val > 4 else val
        self.set_reg(self.REG2, 4-val, 16+2*self.channel, 2)


    def set_offset(self, val):
        self.set_reg(self.REG2, val, 8*self.channel, 8)


    def set_phase(self, val):
        self.set_reg(self.REG2, val, 20 + 2*self.channel, 2)


    def __str__(self):
        reg1 = mem32[self.REG1]
        reg2 = mem32[self.REG2]
        return f'reg1:{reg1:08X} reg2:{reg2:08X}'
