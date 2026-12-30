"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomInitialized
    target = RoomTarget()