"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomStateChanged
    target = RoomTarget()