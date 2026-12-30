"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomExpired
    target = RoomTarget()