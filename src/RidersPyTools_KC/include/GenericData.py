import dolphin_memory_engine as DME
from .OffsetAttr import OffsetAttr
from .Constants import *

# Our metaclass for data read/writes. Use this in all classes that need to read/write from Dolphin mem.
class MetaDME:
    def __getattr__(self, name):
        # We get this init state from the class rather than global scope.
        if self._INIT_STATE:
            return None
        # This gets our types and offsets (users cannot get these, they are protected from frontend).
        type_to_read = vars(self.__getattribute__(name))["_datatype"]
        offset_to_read = vars(self.__getattribute__(name))["_offset"]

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
            raise RuntimeError

    def __setattr__(self, name, value):
        # On startup, this allows everything to be assigned to the player object.
        # We NEED this for init ONLY.
        # Once every struct variable is done, SET INIT_STATE = False.
        # Once that is done, this will retrieve data from DME instead of setting the attribute's value.
        # We get this init state from the class rather than global scope.
        if self._INIT_STATE:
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
                return DME.write_bytes(offset_to_write, int(value).to_bytes(2, byteorder='big'))
            if type_to_write == u32 or type_to_write == s32 or type_to_write == vu32:
                return DME.write_word(offset_to_write, value)
            if type_to_write == f32:
                return DME.write_float(offset_to_write, value)
        except RuntimeError as e:
            print("RuntimeError: DME is " + str(e) + ". Failed to write new value.")
            raise RuntimeError  # Raise error to notify script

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
                    return DME.read_byte(offset_to_read)
                if type_to_read == u16 or type_to_read == s16:
                    return int.from_bytes(DME.read_bytes(offset_to_read, 2), "big")
                if type_to_read == u32 or type_to_read == s32 or type_to_read == vu32:
                    return DME.read_word(offset_to_read)
                if type_to_read == f32:
                    return DME.read_float(offset_to_read)
                if value_read is None:
                    # No types were valid, read bytes instead
                    return DME.read_bytes(offset_to_read, type_to_read)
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
                return DME.write_byte(offset_to_write, value)
            if type_to_write == u16 or type_to_write == s16:
                return DME.write_bytes(offset_to_write, value)
            if type_to_write == u32 or type_to_write == s32 or type_to_write == vu32:
                return DME.write_word(offset_to_write, value)
            if type_to_write == f32:
                return DME.write_float(offset_to_write, value)
        except RuntimeError as e:
            print("RuntimeError: DME is " + str(e) + ". Failed to write new value.")
            raise RuntimeError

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

    def __hash__(self):
        return hash(getattr(self, "READ_FROM_DME"))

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