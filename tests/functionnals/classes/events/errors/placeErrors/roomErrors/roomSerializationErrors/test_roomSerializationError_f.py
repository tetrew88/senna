"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.roomSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomSerializationError
    target = RoomTarget()