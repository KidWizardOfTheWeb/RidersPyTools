import dolphin_memory_engine as DME
from .OffsetAttr import OffsetAttr
from .Constants import *

class GenericData(OffsetAttr):
    def __getattribute__(self, name):
        # This gets our types and offsets (users cannot get these, they are protected from frontend).
        type_to_read = vars(super(GenericData, self))['_datatype']
        offset_to_read = vars(super(GenericData, self))['_offset']

        # Check our types, read from game, return value if found
        if 'READ_FROM_DME' in name:
            try:
                value_read = None
                if type_to_read == u8 or type_to_read == s8 or type_to_read == Bool:
                    value_read = DME.read_byte(offset_to_read)
                if type_to_read == u16 or type_to_read == s16:
                    value_read = int.from_bytes(DME.read_bytes(offset_to_read, 2), "big")
                if type_to_read == u32 or type_to_read == s32 or type_to_read == vu32:
                    value_read = DME.read_word(offset_to_read)
                if type_to_read == f32:
                    value_read = DME.read_float(offset_to_read)
                if value_read is None:
                    # No types were valid, read bytes instead
                    value_read = DME.read_bytes(offset_to_read, type_to_read)
                return value_read
            except RuntimeError as e:
                print("RuntimeError: DME is " + str(e) + ". Failed to return value.")
                raise RuntimeError # Raise error to notify script
        return vars(super(GenericData, self))

    def __setattr__(self, name, value):
        # This gets our types and offsets (users cannot get these, they are protected from frontend).
        type_to_write = vars(super(GenericData, self))['_datatype']
        offset_to_write = vars(super(GenericData, self))['_offset']

        # Check our types, read from game, return value if found
        try:
            if type_to_write == u8 or type_to_write == s8 or type_to_write == Bool:
                DME.write_byte(offset_to_write, value)
            if type_to_write == u16 or type_to_write == s16:
                DME.write_byte(offset_to_write, value)
            if type_to_write == u32 or type_to_write == s32 or type_to_write == vu32:
                DME.write_word(offset_to_write, value)
            if type_to_write == f32:
                DME.write_float(offset_to_write, value)
            return
        except RuntimeError as e:
            print("RuntimeError: DME is " + str(e) + ". Failed to write new value.")
        return

    # Define generics as int comparisons, since most of this is int based.
    def __lt__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") < other

    def __le__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") <= other

    def __eq__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") == other

    def __ne__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") != other

    def __gt__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") > other

    def __ge__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") >= other

    def __hex__(self):
        return hex(getattr(self, "READ_FROM_DME"))

    def __int__(self):
        return int(getattr(self, "READ_FROM_DME"))

    def __index__(self):
        return int(getattr(self, "READ_FROM_DME"))

    def __float__(self):
        return float(getattr(self, "READ_FROM_DME"))

    def __repr__(self):
        return str(getattr(self, "READ_FROM_DME"))

    def __str__(self):
        return str(getattr(self, "READ_FROM_DME"))

    def __format__(self, format_spec):
        return format(getattr(self, "READ_FROM_DME"), format_spec)

    # Is this really needed?? This does a double process with eq dunder method, that's a double poll issue.
    # def __hash__(self):
    #     return hash(getattr(self, "READ_FROM_DME"))

    def __add__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") + other

    def __radd__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other + getattr(self, "READ_FROM_DME")

    def __sub__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") - other

    def __rsub__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other - getattr(self, "READ_FROM_DME")

    def __mul__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") * other

    def __rmul__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other * getattr(self, "READ_FROM_DME")

    def __truediv__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") / other

    def __rtruediv__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return  other / getattr(self, "READ_FROM_DME")

    def __floordiv__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") // other

    def __rfloordiv__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other // getattr(self, "READ_FROM_DME")

    def __mod__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") % other

    def __rmod__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other % getattr(self, "READ_FROM_DME")

    def __pow__(self, power):
        return getattr(self, "READ_FROM_DME") ** power

    def __rpow__(self, power):
        return power ** getattr(self, "READ_FROM_DME")

    def __lshift__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") << other

    def __rlshift__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other << getattr(self, "READ_FROM_DME")

    def __rshift__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") >> other

    def __rrshift__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other >> getattr(self, "READ_FROM_DME")

    def __invert__(self):
        return ~getattr(self, "READ_FROM_DME")

    def __and__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") & other

    def __rand__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other & getattr(self, "READ_FROM_DME")

    def __or__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") | other

    def __ror__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other | getattr(self, "READ_FROM_DME")

    def __xor__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return getattr(self, "READ_FROM_DME") ^ other

    def __rxor__(self, other):
        if isinstance(other, GenericData):
            other = getattr(other, "READ_FROM_DME")
        return other ^ getattr(self, "READ_FROM_DME")

    def __abs__(self):
        return abs(getattr(self, "READ_FROM_DME"))

    def __neg__(self):
        return -getattr(self, "READ_FROM_DME")

    def __bytes__(self):
        return bytes(getattr(self, "READ_FROM_DME"))

    def __init__(self, addr, datatype):
        super().__init__(addr, datatype)
        # super().__setattr__(str(name), OffsetAttr(offset=addr, datatype=datatype))
        pass