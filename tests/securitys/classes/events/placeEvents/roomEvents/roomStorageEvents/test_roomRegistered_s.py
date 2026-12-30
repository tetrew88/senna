"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomRegistered
    target = RoomTarget()