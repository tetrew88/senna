"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomUnregistered
    target = RoomTarget()