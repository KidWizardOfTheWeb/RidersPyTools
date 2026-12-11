from .GenericData import GenericData, MetaDME
from .Constants import *

class Controller(MetaDME):
    _INIT_STATE = True
    def __init__(self, ptr_start_addr, datatype):
        self._INIT_STATE = True
        # Offset attributes:
        # 1. Player Struct offset: 0x0
        # 2. Datatype: ptr
        # 3. ptr address

        # This will NOT call __setattr__
        # TODO: we need a way to store the ptr and call it if this class is called on it's own.
        # super().__init__(0x0, datatype, ptr_start_addr)
        # Temp, store ptr as a private value.
        self._ptr = ptr_start_addr

        # Do a DME read at the start here of bytes length of struct, then parse that output for the rest here

        # Set attributes here
        self.timeSinceLastInput = GenericData(ptr_start_addr + 0x0, u32)
        self.unk4 = GenericData(ptr_start_addr + 0x4, u32)
        self.holdFaceButtons = GenericData(ptr_start_addr + 0x8, Flag("Buttons"))
        self.toggleFaceButtons = GenericData(ptr_start_addr + 0xc, Flag("Buttons"))
        self.filler = GenericData(ptr_start_addr + 0x10, fillerData(0x8))
        self.leftStickHorizontal = GenericData(ptr_start_addr + 0x18, s8)
        self.leftStickVertical = GenericData(ptr_start_addr + 0x19, s8)
        self.leftTriggerAnalog = GenericData(ptr_start_addr + 0x1a, u8)
        self.rightTriggerAnalog = GenericData(ptr_start_addr + 0x1a, u8)
        self.rightStickHorizontal = GenericData(ptr_start_addr + 0x1c, s8)
        self.rightStickVertical = GenericData(ptr_start_addr + 0x1d, s8)
        self.port = GenericData(ptr_start_addr + 0x1e, u8)
        self.filler3 = GenericData(ptr_start_addr + 0x1f, fillerData(0x5))
        self.initStatus2 = GenericData(ptr_start_addr + 0x24, u32)
        self.initStatus = GenericData(ptr_start_addr + 0x28, Bool)
        self.unk29 = GenericData(ptr_start_addr + 0x29, Bool)
        self.filler4 = GenericData(ptr_start_addr + 0x2a, fillerData(0x6))

        self._INIT_STATE = False
        pass