"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomSaved
    target = RoomTarget()