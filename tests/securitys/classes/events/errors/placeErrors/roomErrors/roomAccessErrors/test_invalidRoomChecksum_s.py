"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.invalidRoomChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidRoomChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidRoomChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidRoomChecksum
    target = RoomTarget()