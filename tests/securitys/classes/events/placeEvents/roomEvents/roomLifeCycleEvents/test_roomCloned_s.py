"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomCloned
    target = RoomTarget()