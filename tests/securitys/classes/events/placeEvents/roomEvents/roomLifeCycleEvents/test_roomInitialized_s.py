"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomInitialized
    target = RoomTarget()