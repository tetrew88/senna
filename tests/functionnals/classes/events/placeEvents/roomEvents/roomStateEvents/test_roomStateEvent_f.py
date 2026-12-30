"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomStateEvent
    target = RoomTarget()