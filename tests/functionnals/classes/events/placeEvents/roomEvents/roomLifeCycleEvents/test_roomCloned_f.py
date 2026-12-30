"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomCloned
    target = RoomTarget()