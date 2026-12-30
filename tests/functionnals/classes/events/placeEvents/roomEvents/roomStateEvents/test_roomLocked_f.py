"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomLocked
    target = RoomTarget()