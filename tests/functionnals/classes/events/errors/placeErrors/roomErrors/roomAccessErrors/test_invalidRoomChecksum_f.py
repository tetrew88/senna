"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.invalidRoomChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidRoomChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidRoomChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidRoomChecksum
    target = RoomTarget()