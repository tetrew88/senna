"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomLoaded
    target = RoomTarget()