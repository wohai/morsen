
import sys
import binascii

# ansi color codes
Ansi_Default         =  0
Ansi_Black           = 30
Ansi_Red             = 31
Ansi_Green           = 32
Ansi_Yellow          = 33
Ansi_Blue            = 34
Ansi_Magenta         = 35
Ansi_Cyan            = 36
Ansi_White           = 37
Ansi_Bright_Black    = 90
Ansi_Bright_Red      = 91
Ansi_Bright_Green    = 92
Ansi_Bright_Yellow   = 93
Ansi_Bright_Blue     = 94
Ansi_Bright_Magenta  = 95
Ansi_Bright_Cyan     = 96
Ansi_Bright_White    = 97

# text colors
colors = {
    'M': Ansi_Black       , # message
    'E': Ansi_Red         , # error
    'W': Ansi_Magenta     , # warning
    'I': Ansi_Blue        , # info
    'V': Ansi_Green       , # verbose
    'R': Ansi_Bright_Blue , # receive
    'T': Ansi_Bright_Green, # transmit
    }

flags = {'*': 'EW'}

def disable(mod, lvl):
    '''remove level from module.'''
    mod = mod.strip().upper()
    lvl = lvl.strip().upper()
    if mod in flags:
        for c in lvl:
            flags[mod] = flags[mod].replace(c, '')


def enable(mod, lvl):
    '''enable level for module.'''
    mod = mod.strip().upper()
    lvl = lvl.strip().upper()
    if mod in flags:
        for l in lvl:
            if l not in flags[mod]:
                flags[mod] += l
    else:
        flags[mod] = lvl


def set(mod, lvl):
    '''sel level for module.'''
    mod = mod.strip().upper()
    lvl = lvl.strip().upper()
    flags[mod] = lvl


def local(text, mode='D'):
    '''local text output.'''
    color = colors[mode]
    sys.stdout.write('\x1B[{:d}m'.format(color)) # switch to other color
    sys.stdout.write(text)                       # text output
    sys.stdout.write('\r\n')                     # newline
    sys.stdout.write('\x1B[0m')                  # color normal


# start with local text output
write = local


def message(text, mode='M'):
    try:
        module = text.split(None, 1)[0]
        flag = flags[module]
    except (IndexError, KeyError):
        flag = flags['*']
    if mode in flag or mode == 'M':
        write(text, mode)


def error(text):
    message(text, 'E')


def warning(text):
    message(text, 'W')


def info(text):
    message(text, 'I')


def verbose(text):
    message(text, 'V')

