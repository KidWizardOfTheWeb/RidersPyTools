from .GenericData import GenericData, MetaDME
from .Constants import *

# MetaDME extends the universal get/set behaviors for DME so we don't have to ctrl+c->v constantly.
# Finally, good inherited behavior.
class GearStats(MetaDME):
    # Init state prevents setattr from running on init of attributes. Should clear post init.
    _INIT_STATE = True

    def __init__(self, ptr_start_addr, datatype):
        self._INIT_STATE = True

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

        self._INIT_STATE = False
        pass