"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomPriorityChanged
    target = RoomTarget()