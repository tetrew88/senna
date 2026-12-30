"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomStateEvent
    target = RoomTarget()