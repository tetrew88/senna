"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomOperationEvent
    target = RoomTarget()