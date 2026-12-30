"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomLifeCycleEvent
    target = RoomTarget()