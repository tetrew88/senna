"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomPriorityChanged
    target = RoomTarget()