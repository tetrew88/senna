"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomEvent
    target = RoomTarget()