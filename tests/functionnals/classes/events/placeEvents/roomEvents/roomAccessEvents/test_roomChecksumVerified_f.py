"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomChecksumVerified
    target = RoomTarget()