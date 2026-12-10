import dolphin_memory_engine as DME
from .GenericData import GenericData
from .Constants import *

_INIT_STATE = True

class GearStats:
    def __getattr__(self, name):
        global _INIT_STATE

        if _INIT_STATE:
            return None
        # This gets our types and offsets (users cannot get these, they are protected from frontend).
        type_to_read = super(GearStats, self).__getattribute__(name)._datatype
        offset_to_read = super(GearStats, self).__getattribute__(name)._offset

        # Check our types, read from game, return value if found
        try:
            value_read = 0
            if type_to_read == u8 or type_to_read == s8 or type_to_read == Bool:
                return DME.read_byte(offset_to_read)
            if type_to_read == u16 or type_to_read == s16:
                return int.from_bytes(DME.read_bytes(offset_to_read, 2), "big")
            if type_to_read == u32 or type_to_read == s32 or type_to_read == vu32:
                return DME.read_word(offset_to_read)
            if type_to_read == f32:
                return DME.read_float(offset_to_read)
            return value_read
        except RuntimeError as e:
            print("RuntimeError: DME is " + str(e) + ". Failed to return value.")
            return 0
    def __setattr__(self, name, value):
        global _INIT_STATE

        # On startup, this allows everything to be assigned to the player object.
        # We NEED this for init ONLY.
        # Once every struct variable is done, SET INIT_STATE = False.
        # Once that is done, this will retrieve data from DME instead of setting the attribute's value.
        if _INIT_STATE:
            super().__setattr__(name, value)
            return
        # This gets our types and offsets (users cannot get these, they are protected from frontend).
        type_to_write = vars(self.__getattribute__(name))["_datatype"]
        offset_to_write = vars(self.__getattribute__(name))["_offset"]

        # Check our types, read from game, return value if found
        try:
            if type_to_write == u8 or type_to_write == s8 or type_to_write == Bool:
                return DME.write_byte(offset_to_write, value)
            if type_to_write == u16 or type_to_write == s16:
                return DME.write_bytes(offset_to_write, value)
            if type_to_write == u32 or type_to_write == s32 or type_to_write == vu32:
                return DME.write_word(offset_to_write, value)
            if type_to_write == f32:
                return DME.write_float(offset_to_write, value)
        except RuntimeError as e:
            print("RuntimeError: DME is " + str(e) + ". Failed to write new value.")
            raise RuntimeError  # Raise error to notify script

    def __init__(self, ptr_start_addr, datatype):
        global _INIT_STATE
        _INIT_STATE = True

        # Set attributes here
        self.baseTopSpeed = GenericData(ptr_start_addr + 0x0, f32)
        self.baseAccel = GenericData(ptr_start_addr + 0x4, f32)
        self.topSpeed = GenericData(ptr_start_addr + 0x8, f32)
        self.tier1Accel = GenericData(ptr_start_addr + 0xc, f32)
        self.tier2Accel = GenericData(ptr_start_addr + 0x10, f32)
        self.tier3Accel = GenericData(ptr_start_addr + 0x14, f32)
        self.offroadSpeedCap = GenericData(ptr_start_addr + 0x18, f32)
        self.maxAir = GenericData(ptr_start_addr + 0x1c, s32)
        self.airDrain = GenericData(ptr_start_addr + 0x20, s32)
        self.driftCost = GenericData(ptr_start_addr + 0x24, s32)
        self.boostCost = GenericData(ptr_start_addr + 0x28, s32)
        self.tornadoCost = GenericData(ptr_start_addr + 0x2c, s32)
        self.driftDashSpeed = GenericData(ptr_start_addr + 0x30, f32)
        self.boostSpeed = GenericData(ptr_start_addr + 0x34, f32)

        _INIT_STATE = False
        pass