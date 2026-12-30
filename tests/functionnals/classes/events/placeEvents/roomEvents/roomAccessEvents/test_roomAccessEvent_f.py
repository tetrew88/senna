"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomAccessEvent
    target = RoomTarget()