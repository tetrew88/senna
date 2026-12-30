"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomExpired
    target = RoomTarget()